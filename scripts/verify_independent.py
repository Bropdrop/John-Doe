#!/usr/bin/env python3
"""Independently verify JOHNDOE-001 metrics directly from the published CSV.

This preserves the 60-digit Decimal calculations used for numerical_review.txt.
It does not import or execute analyze_profile.py and writes no files. Means and
variances use sums and sums of squares. Two-level fits use within-group sums of
squares divided by full-profile sample variances, without the analysis module's
standardization implementation. No significance tests or locations are inferred.

Run from any working directory: python /path/to/scripts/verify_independent.py
Outputs JSON; exits nonzero on a comparison failure or input/runtime error.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from decimal import Decimal, getcontext
from pathlib import Path


def main() -> int:
    getcontext().prec = 60
    base = Path(__file__).resolve().parents[1]
    source = base / "sources/pone.0275902.s004.csv"
    raw = source.read_bytes()
    records = list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))
    rows = [
        {k: (v if k == "id" else Decimal(v)) for k, v in record.items()}
        for record in records
    ]
    metrics = json.loads(
        (base / "results/JOHNDOE-001/metrics.json").read_text(),
        parse_float=Decimal,
    )
    columns = {
        "sulfur": ("s34", "s34.SD"),
        "hydrogen": ("d2H", "d2H.sd"),
        "carbon": ("d13C", "d13C.sd"),
        "nitrogen": ("d15N", "d15N.sd"),
    }
    checks = 0
    failures: list[str] = []
    max_error = Decimal(0)
    tolerance = Decimal("0.000000000051")

    def test_equal(name, observed, expected):
        nonlocal checks
        checks += 1
        if observed != expected:
            failures.append(
                f"{name}: observed {observed!r}; independently expected {expected!r}"
            )

    def test_number(name, observed, expected):
        nonlocal checks, max_error
        checks += 1
        error = abs(Decimal(observed) - Decimal(expected))
        max_error = max(max_error, error)
        if error > tolerance:
            failures.append(
                f"{name}: observed {observed}; independently expected {expected}; "
                f"abs error {error}"
            )

    def mean(values):
        return sum(values, Decimal(0)) / Decimal(len(values))

    def variance(values):
        n = Decimal(len(values))
        return (
            sum((v * v for v in values), Decimal(0))
            - sum(values, Decimal(0)) ** 2 / n
        ) / (n - 1)

    def split(data, col, cut):
        first = [r[col] for r in data if r["length"] <= cut]
        second = [r[col] for r in data if r["length"] > cut]
        return {
            "cut_cm": cut,
            "near_n": len(first),
            "far_n": len(second),
            "near_mean_permil": mean(first),
            "far_mean_permil": mean(second),
            "far_minus_near_permil": mean(second) - mean(first),
        }

    def compare_split(name, observed, expected):
        for key, value in expected.items():
            if key in ("near_n", "far_n"):
                test_equal(f"{name}.{key}", observed[key], value)
            else:
                test_number(f"{name}.{key}", observed[key], value)

    def sse(values):
        return (
            sum((v * v for v in values), Decimal(0))
            - sum(values, Decimal(0)) ** 2 / Decimal(len(values))
        )

    actual_hash = hashlib.sha256(raw).hexdigest()
    test_equal("source_sha256", metrics["source_sha256"], actual_hash)
    test_equal("observed_sections", metrics["observed_sections"], len(rows))
    test_equal(
        "length_vector",
        [r["length"] for r in rows],
        [Decimal(i) / 2 for i in range(1, 28)],
    )
    test_equal("individuals", metrics["individuals"], 1)
    test_equal(
        "length_cm", metrics["length_cm"], [Decimal("0.5"), Decimal("13.5")]
    )
    test_equal(
        "zero_sd_cells",
        metrics["zero_analytical_sd_cells"],
        [
            {"length_cm": r["length"], "field": sd}
            for r in rows
            for col, sd in columns.values()
            if r[sd] == 0
        ],
    )

    for name, (col, sd) in columns.items():
        values = [r[col] for r in rows]
        expected_summary = {
            "mean_permil": mean(values),
            "sample_sd_permil": variance(values).sqrt(),
            "minimum_permil": min(values),
            "maximum_permil": max(values),
        }
        for key, value in expected_summary.items():
            test_number(
                f"summary.{name}.{key}", metrics["summary"][name][key], value
            )
        for i, value in enumerate(
            [min(r[sd] for r in rows), max(r[sd] for r in rows)]
        ):
            test_number(
                f"summary.{name}.reported_sd_range.{i}",
                metrics["summary"][name]["reported_analytical_sd_range_permil"][i],
                value,
            )
        result = split(rows, col, Decimal(5))
        compare_split(
            f"5cm.{name}", metrics["descriptive_split_at_5cm"][name], result
        )
        for index, cut in enumerate(map(Decimal, ("4", "4.5", "5", "5.5", "6"))):
            trial = split(rows, col, cut)
            compare_split(
                f"cut_sensitivity.{name}.{cut}",
                metrics["cut_sensitivity"][name][index],
                trial,
            )
        trials = []
        for omitted in range(len(rows)):
            subset = [r for j, r in enumerate(rows) if j != omitted]
            trials.append(
                (
                    split(subset, col, Decimal(5))["far_minus_near_permil"],
                    rows[omitted]["length"],
                )
            )
        low = min(trials)
        high = max(trials)
        test_number(
            f"leave_one.{name}.min",
            metrics["leave_one_section_out"][name]["min_delta_permil"],
            low[0],
        )
        test_number(
            f"leave_one.{name}.max",
            metrics["leave_one_section_out"][name]["max_delta_permil"],
            high[0],
        )

    hydrogen_omit = split(
        [r for r in rows if r["length"] != Decimal(6)], "d2H", Decimal(5)
    )
    compare_split("hydrogen_without_6cm", metrics["hydrogen_without_6cm"], hydrogen_omit)

    for key, names in {
        "SCN": ["sulfur", "carbon", "nitrogen"],
        "all_four": ["sulfur", "hydrogen", "carbon", "nitrogen"],
        "SH": ["sulfur", "hydrogen"],
    }.items():
        variables = [columns[name][0] for name in names]
        vars_ = {v: variance([r[v] for r in rows]) for v in variables}
        baseline = sum(
            (sse([r[v] for r in rows]) / vars_[v] for v in variables), Decimal(0)
        )
        candidates = []
        for nleft in range(4, len(rows) - 3):
            cost = sum(
                (
                    (sse([r[v] for r in rows[:nleft]])
                     + sse([r[v] for r in rows[nleft:]])) / vars_[v]
                    for v in variables
                ),
                Decimal(0),
            )
            boundary = (rows[nleft - 1]["length"] + rows[nleft]["length"]) / 2
            candidates.append((cost, boundary))
        cost, boundary = min(candidates)
        expected = {
            "best_cut_cm": boundary,
            "standardized_one_level_sse": baseline,
            "standardized_two_level_sse": cost,
            "sse_reduction_fraction": 1 - cost / baseline,
        }
        test_equal(
            f"fit.{key}.variables",
            metrics["exploratory_two_mean_fit"][key]["variables"],
            names,
        )
        for field, value in expected.items():
            test_number(
                f"fit.{key}.{field}",
                metrics["exploratory_two_mean_fit"][key][field],
                value,
            )

    for index, rate in enumerate(map(Decimal, ("0.8", "1", "1.2", "1.5"))):
        expected = {
            "growth_cm_per_month": rate,
            "nominal_5cm_age_months": Decimal(5) / rate,
            "nominal_13_5cm_age_months": Decimal("13.5") / rate,
        }
        for field, value in expected.items():
            test_number(
                f"growth.{index}.{field}",
                metrics["illustrative_growth_scenarios"][index][field],
                value,
            )
    for field in (
        "published_geographic_maps_reproduced",
        "individual_identified",
        "significance_testing_performed",
        "growth_rates_estimated_for_this_person",
        "new_geographic_lead_claimed",
    ):
        test_equal(f"scope.{field}", metrics["scope"][field], False)
    test_equal(
        "scope.raw_profile_recalculated", metrics["scope"]["raw_profile_recalculated"], True
    )

    print(json.dumps({
        "status": "PASS" if not failures else "FAIL",
        "comparisons": checks,
        "failure_count": len(failures),
        "failures": failures,
        "decimal_precision": getcontext().prec,
        "max_abs_error": str(max_error),
        "tolerance": str(tolerance),
        "source_sha256": actual_hash,
        "source": "sources/pone.0275902.s004.csv",
        "metrics": "results/JOHNDOE-001/metrics.json",
        "files_written": False,
    }, indent=2))
    return 1 if failures else 0


if __name__ == "__main__":
    try:
        exit_code = main()
    except Exception as exc:
        print(json.dumps({
            "status": "ERROR",
            "error_type": type(exc).__name__,
            "message": str(exc),
            "files_written": False,
        }, indent=2))
        exit_code = 1
    sys.exit(exit_code)
