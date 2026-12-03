# Validation record

## Scientific scope

| Claim | Status |
|---|---|
| Public case still displayed as unidentified when retrieved | Verified against live primary HTML |
| Primary record date and case-number discrepancies | Verified; explanation unknown |
| Original seven journal supplements preserved | Verified by recorded SHA-256 and byte lengths |
| Numeric profile recalculated from 27 sections | Completed |
| Independent arithmetic review | 221 comparisons passed, zero failures |
| Figure rendering | PNG inspected visually; labels and measured values checked |
| Released R source and pinned assignR pathway reviewed | Static audit completed |
| Original R execution | Not run |
| Published geographic maps reproduced | Not completed |
| Effect of variance/SD mismatch on original maps | Unknown; historical rasters unavailable |
| Identification or new geographic lead | None established |

## Reproducible checks

`python scripts/verify_sources.py` checks all files in the frozen preservation manifest and flags missing, changed or unlisted evidence files.

`python scripts/analyze_profile.py --output /tmp/johndoe-profile-replay` recreates numerical JSON and CSV with the standard library. The CI workflow compares these bytes with the committed numerical outputs.

`python scripts/verify_independent.py` checks the committed output using independent 60-digit Decimal formulas, including sums and sums of squares rather than the analysis implementation's normalized-vector SSE. It does not import or execute the analysis module. The recorded tolerance is 5.1 × 10⁻¹¹; maximum observed discrepancy was 4.8148148148 × 10⁻¹¹.

The main calculation and independent verifier are complementary: replay checks that the code reproduces the archive; the Decimal check independently checks its arithmetic. Source-hash checks protect the retained inputs. None certifies a geographic or forensic conclusion.

## Environment and CI

Local numerical and rendering work used Python 3.12 from the provided runtime. The CI matrix checks Python 3.11 and 3.13 with no third-party numerical dependencies. Plotting is optional and excluded from the cross-version byte-replay gate; renderer output can depend on plotting/font versions.

GitHub Actions are pinned to exact commit SHAs. The workflow has read-only repository permissions and does not use secrets or run the original external R code. Remote run status is evidenced by the actual GitHub Actions run, not presumed from local checks.
