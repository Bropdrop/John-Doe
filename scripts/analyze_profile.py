#!/usr/bin/env python3
"""Descriptive replay of the released Halifax hair profile; no geolocation.

The original CSV is read without modification. Numerical outputs use only the
Python standard library. --plot optionally uses matplotlib. All windows and
sensitivity calculations are exploratory descriptions of one hair bundle.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "sources" / "pone.0275902.s004.csv"
SOURCE_SHA256 = "17b242d825573e4e05293dc489096d391d449075e7743d8392ced0c1a41c9aa5"
VARIABLES = {
    "sulfur": ("s34", "s34.SD"),
    "hydrogen": ("d2H", "d2H.sd"),
    "carbon": ("d13C", "d13C.sd"),
    "nitrogen": ("d15N", "d15N.sd"),
}


def rounded(value: float) -> float:
    return round(float(value), 10)


def load_rows(path: Path = SOURCE) -> list[dict]:
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SOURCE_SHA256:
        raise ValueError("Original Halifax data hash mismatch; investigate source change")
    reader = csv.DictReader(raw.decode("utf-8-sig").splitlines())
    required = {"id", "length"} | {v for pair in VARIABLES.values() for v in pair}
    if set(reader.fieldnames or []) != required:
        raise ValueError("Unexpected original CSV schema")
    rows = [{key: val if key == "id" else float(val) for key, val in row.items()}
            for row in reader]
    if [r["length"] for r in rows] != [i / 2 for i in range(1, 28)]:
        raise ValueError("Expected 27 ordered half-centimetre samples")
    for row in rows:
        for field, value in row.items():
            if field != "id" and not math.isfinite(value):
                raise ValueError(f"Non-finite value: {field}")
        for _, sd in VARIABLES.values():
            if row[sd] < 0:
                raise ValueError(f"Negative reported precision: {sd}")
    return rows


def contrast(rows: list[dict], variable: str, cut: float) -> dict:
    field, _ = VARIABLES[variable]
    near = [r[field] for r in rows if r["length"] <= cut]
    far = [r[field] for r in rows if r["length"] > cut]
    if not near or not far:
        raise ValueError("Each comparison group must be nonempty")
    return {
        "cut_cm": cut,
        "near_n": len(near),
        "far_n": len(far),
        "near_mean_permil": rounded(statistics.mean(near)),
        "far_mean_permil": rounded(statistics.mean(far)),
        "far_minus_near_permil": rounded(statistics.mean(far) - statistics.mean(near)),
    }


def best_two_mean_cut(rows: list[dict], variables: list[str]) -> dict:
    """Exhaustive descriptive two-level fit, equal variance scaling by isotope.

    Each isotope is divided by its full-profile sample SD. Min 4 observed
    sections per side. This returns a fit diagnostic, not a transition date,
    an inferential confidence interval, or evidence of geographic movement.
    """
    scales = {v: statistics.stdev(r[VARIABLES[v][0]] for r in rows) for v in variables}
    one_level_sse = 0.0
    for v in variables:
        data = [r[VARIABLES[v][0]] / scales[v] for r in rows]
        mean = statistics.mean(data)
        one_level_sse += sum((x - mean) ** 2 for x in data)
    candidates = []
    for k in range(4, len(rows) - 3):
        cut = (rows[k - 1]["length"] + rows[k]["length"]) / 2
        sse = 0.0
        for v in variables:
            field, _ = VARIABLES[v]
            for group in (rows[:k], rows[k:]):
                vals = [r[field] / scales[v] for r in group]
                avg = statistics.mean(vals)
                sse += sum((x - avg) ** 2 for x in vals)
        candidates.append((sse, cut))
    sse, cut = min(candidates)
    return {
        "variables": variables,
        "best_cut_cm": cut,
        "standardized_one_level_sse": rounded(one_level_sse),
        "standardized_two_level_sse": rounded(sse),
        "sse_reduction_fraction": rounded(1 - sse / one_level_sse),
        "interpretation": "exploratory fit only; not a p-value, time or route",
    }


def build_metrics(rows: list[dict]) -> dict:
    summary = {}
    for variable, (field, sd) in VARIABLES.items():
        values = [r[field] for r in rows]
        summary[variable] = {
            "mean_permil": rounded(statistics.mean(values)),
            "sample_sd_permil": rounded(statistics.stdev(values)),
            "minimum_permil": min(values),
            "maximum_permil": max(values),
            "reported_analytical_sd_range_permil": [min(r[sd] for r in rows), max(r[sd] for r in rows)],
        }
    contrasts = {v: contrast(rows, v, 5.0) for v in VARIABLES}
    cut_sensitivity = {
        v: [contrast(rows, v, c) for c in [4.0, 4.5, 5.0, 5.5, 6.0]]
        for v in VARIABLES
    }
    leave_one_out = {}
    for v in VARIABLES:
        values = [contrast(rows[:i] + rows[i + 1:], v, 5.0)["far_minus_near_permil"]
                  for i in range(len(rows))]
        leave_one_out[v] = {
            "min_delta_permil": min(values),
            "max_delta_permil": max(values),
            "interpretation": "leave-one-section sensitivity; not a confidence interval",
        }
    hydrogen_without_6cm = contrast([r for r in rows if r["length"] != 6.0], "hydrogen", 5.0)
    fits = {
        "SCN": best_two_mean_cut(rows, ["sulfur", "carbon", "nitrogen"]),
        "all_four": best_two_mean_cut(rows, list(VARIABLES)),
        "SH": best_two_mean_cut(rows, ["sulfur", "hydrogen"]),
    }
    ages = [
        {"growth_cm_per_month": rate,
         "nominal_5cm_age_months": rounded(5.0 / rate),
         "nominal_13_5cm_age_months": rounded(13.5 / rate)}
        for rate in [0.8, 1.0, 1.2, 1.5]
    ]
    return {
        "analysis_id": "JOHNDOE-001",
        "source_file": "sources/pone.0275902.s004.csv",
        "source_sha256": SOURCE_SHA256,
        "observed_sections": len(rows),
        "individuals": 1,
        "primary_coordinate": "reported hair length in centimetres",
        "length_cm": [rows[0]["length"], rows[-1]["length"]],
        "zero_analytical_sd_cells": [
            {"length_cm": r["length"], "field": sd}
            for r in rows for _, sd in VARIABLES.values() if r[sd] == 0
        ],
        "summary": summary,
        "descriptive_split_at_5cm": contrasts,
        "cut_sensitivity": cut_sensitivity,
        "leave_one_section_out": leave_one_out,
        "hydrogen_without_6cm": hydrogen_without_6cm,
        "exploratory_two_mean_fit": fits,
        "illustrative_growth_scenarios": ages,
        "scope": {
            "raw_profile_recalculated": True,
            "published_geographic_maps_reproduced": False,
            "individual_identified": False,
            "significance_testing_performed": False,
            "growth_rates_estimated_for_this_person": False,
            "new_geographic_lead_claimed": False,
        },
    }


def write_outputs(rows: list[dict], output: Path, plot: bool) -> dict:
    output.mkdir(parents=True, exist_ok=True)
    metrics = build_metrics(rows)
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2, sort_keys=True) + "\n")
    with (output / "descriptive_comparison.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["isotope", "cut_cm", "near_n", "far_n", "near_mean_permil", "far_mean_permil", "far_minus_near_permil"])
        writer.writeheader()
        writer.writerows({"isotope": v, **entry} for v, entry in metrics["descriptive_split_at_5cm"].items())
    if plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
        fig, axes = plt.subplots(4, 1, figsize=(10, 10), sharex=True)
        order = [("nitrogen", r"$\delta^{15}N$", "#3F7868"),
                 ("carbon", r"$\delta^{13}C$", "#252F3F"),
                 ("hydrogen", r"$\delta^{2}H$", "#286AA3"),
                 ("sulfur", r"$\delta^{34}S$", "#B06531")]
        for ax, (v, label, color) in zip(axes, order):
            field, sd = VARIABLES[v]
            ax.errorbar([r["length"] for r in rows], [r[field] for r in rows],
                        yerr=[r[sd] for r in rows], fmt="o-", color=color,
                        lw=1.4, ms=4, capsize=3, elinewidth=1)
            ax.axvline(5.25, color="#7D8791", linestyle="--", linewidth=1)
            ax.axvspan(0.25, 5.25, color="#E9EDF0", alpha=0.6)
            ax.set_ylabel(label + " (‰)")
            ax.grid(axis="y", color="#E5E7EB", linewidth=0.8)
            ax.spines[["top", "right"]].set_visible(False)
        axes[0].text(0.03, 1.04, "Near-end group: 0.5–5 cm", transform=axes[0].transAxes, fontsize=9)
        axes[0].text(0.57, 1.04, "Far-end group: 5.5–13.5 cm", transform=axes[0].transAxes, fontsize=9)
        axes[-1].set_xlabel("Reported distance along hair (cm); increasing distance is interpreted as older material")
        axes[-1].set_xticks([0.5] + list(range(2, 14, 2)) + [13.5])
        axes[-1].set_xlim(0.2, 13.8)
        fig.suptitle("Halifax Airport John Doe | Released hair measurements", fontsize=17, fontweight="bold", y=0.98)
        fig.text(0.5, 0.943, "Independent plot of 27 sections from one hair bundle · No locations inferred", ha="center", fontsize=11, color="#4B5563")
        fig.text(0.08, 0.035, "Bars: reported analytical SD only. They exclude chronology, diet, preservation and map uncertainty.\nSource: Bataille et al. (2022), PLOS ONE, supplement .s004. Dashed line separates the descriptive groups.", fontsize=9, color="#4B5563")
        fig.subplots_adjust(left=0.11, right=0.97, top=0.90, bottom=0.11, hspace=0.18)
        fig.savefig(output / "hair_profile.png", dpi=180, metadata={"Software": "JOHNDOE-001 descriptive replay"})
        fig.savefig(output / "hair_profile.svg", metadata={"Date": None})
        plt.close(fig)
    return metrics


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "JOHNDOE-001")
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    metrics = write_outputs(load_rows(), args.output, args.plot)
    print(json.dumps({"output": str(args.output.resolve()), "sections": metrics["observed_sections"],
                      "map_reproduction": False, "identification": False}, indent=2))


if __name__ == "__main__":
    main()
