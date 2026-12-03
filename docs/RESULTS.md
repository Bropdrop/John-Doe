# JOHNDOE-001 results

Research date: 2 December 2026, America/Halifax.

## Outcome

**The measured hair profile has been independently recalculated. Geographic map reproduction remains incomplete. No person has been identified.**

This milestone establishes a reproducible starting point: primary case sources, original research supplements, numerical descriptive results, and a detailed audit of the released scripts. It does not establish a new geographic lead or overturn the researchers' travel hypothesis.

## 1. The official public case is still presented as unidentified

The [national record](https://www.services.rcmp-grc.gc.ca/missing-disparus/case-dossier.jsf?case=2014031015) was retrieved directly. Its modification field is May 10, 2023. The displayed December 2, 2026 “As of” date is not treated as evidence that investigators updated the record that day.

The original RCMP appeal gives October 8, 2004 as the discovery date; the national record gives October 12. Their police reference numbers also differ. The earlier appeal supplies November 18, 2005 for exhumation. These are source-reconciliation questions; no suspicious explanation is inferred. See [the case ledger](../analysis/CASE_RECORD.md).

## 2. The original measurements can be independently checked

The principal source is [Bataille et al. (2022)](https://doi.org/10.1371/journal.pone.0275902), with 27 sections in supplementary file `.s004`. This project preserves the exact original measurement bytes, uses the numerical `length` field, and maps the actual supplied precision-column names explicitly.

The recalculated summaries are: carbon mean −19.0767‰ with sample SD 0.5069‰; nitrogen mean 9.0593‰ with sample SD 0.2456‰; and hydrogen range −69.33 to −57.24‰. These values were calculated directly from the released measurements.

### Fixed descriptive comparison

The article motivates a change around 5 cm under its nominal time scale. We compare the 10 observations at 0.5–5 cm with the 17 at 5.5–13.5 cm. “Near” and “far” denote positions in the supplied length coordinate; the older/younger interpretation remains dependent on alignment.

| Marker | Near mean, 0.5–5 cm | Far mean, 5.5–13.5 cm | Far minus near |
|---|---:|---:|---:|
| Sulfur δ34S | 2.1100‰ | 3.3906‰ | +1.2806‰ |
| Carbon δ13C | −19.5640‰ | −18.7900‰ | +0.7740‰ |
| Nitrogen δ15N | 8.7730‰ | 9.2276‰ | +0.4546‰ |
| Hydrogen δ2H | −59.9480‰ | −60.7330‰ | −0.7850‰ |

These are unweighted descriptive means. They do not estimate a population effect or an individual's location.

### Sensitivity

For comparison boundaries at 4, 4.5, 5, 5.5 and 6 cm, the far-minus-near difference remains positive for sulfur (+1.2098 to +1.4797‰), carbon (+0.6815 to +0.7773‰) and nitrogen (+0.3917 to +0.4789‰). Hydrogen spans −1.5078 to +0.5464‰ and changes sign with the boundary.

At the fixed 5 cm boundary, omitting each section in turn preserves the S/C/N difference. Hydrogen's contrast is −0.7850‰ with all sections and −0.2477‰ when the 6 cm observation is omitted. The original observation remains in the main data and calculation; the omission is a labelled sensitivity check, not a correction.

An exploratory two-level fit chooses 4.75 cm for S/C/N and for all four standardized markers, and 3.25 cm for S/H. Those are model-dependent fit summaries. They are distinct from the fixed 5 cm comparison, are not event dates, and have no inferential confidence attached.

**Interpretation:** the recorded chemical contrasts in S/C/N are stable under these limited perturbations. The simple hydrogen contrast is less stable. This does not prove that the profile represents travel, or that hydrogen contains no geographic information. Diet, water sourcing, alignment and other uncertainty require separate evaluation.

## 3. The released geographic pipeline has reproducibility blockers

The scripts expect different filenames and column names from the published tables. The Halifax plotting block expects numerical positions in the first column, but that column contains text labels. Comparison-case plotting blocks use indices 5–7 although the supplied comparison table has four rows. Undefined objects and author-machine paths also prevent a clean fresh-session run.

These are confirmed properties of the released artifacts. They do not prove that the original researchers used those exact unmodified scripts to create their figures. No R scripts were executed during this milestone.

## 4. An uncertainty-unit mismatch warrants priority

The written S1 Script exports the second `gstat::krige` layer under a standard-deviation filename. [gstat documents that layer as prediction variance](https://r-spatial.github.io/gstat/reference/krige.html). There is no square root in that path. S2 then passes the layer into assignR as an SD input. The consumer behavior was checked against [assignR v2.2.1](https://github.com/SPATIAL-Lab/assignR/tree/4b87d35163f97b02970cb612a5e05054ae3d3962), a period-appropriate version, not a demonstrated record of the authors' installed version.

The unit mismatch is confirmed for the released pathway. **Whether the historical raster used in the published figures contains it is not established.** The actual raster has not been inspected. The potential numerical effect cannot be quantified for the case at this stage.

A separate concern is that fixed-map QA and fitted-surface comparisons do not demonstrate that the full model generalizes to withheld locations. The code audit distinguishes hydrogen's recalibration path from the fixed sulfur/dual paths and identifies a false-positive API concern that was ruled out. See [the full audit](../code_audit.txt).

## 5. What remains unknown

- This man's identity, nationality, birthplace, travel route and method of travel.
- Whether the published geographic figures were generated using corrected intermediate files or scripts.
- The exact original raster values, uncertainty definitions, coordinate systems and software environment.
- A validated individual hair-growth rate, calendar chronology, or full postmortem-preservation uncertainty budget.
- The reason official records give different discovery dates and police reference numbers.

## Validation

An independent 60-digit Decimal program recalculated the results directly from the CSV without importing the analysis program. It passed **221 comparisons** with zero failures; the maximum difference was approximately 4.815 × 10⁻¹¹, within ten-decimal output rounding. See [validation](VALIDATION.md) and [the independent review](../analysis/numerical_review.txt).

The next scientific gate is a documented geographic replay with verified uncertainty units and genuinely withheld-location validation. The specific work is recorded in [NEXT_SESSION.md](NEXT_SESSION.md).
