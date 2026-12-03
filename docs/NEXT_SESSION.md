# Continue Bropdrop/John-Doe

Read README.md, AGENTS.md, docs/PROGRESS.md, docs/VALIDATION.md, docs/RESULTS.md, analysis/CASE_RECORD.md, analysis/SCIENTIFIC_REVIEW.md, and code_audit.txt.

## Last checkpoint

JOHNDOE-001 preserved primary sources and independently recalculated 27 sections of the published Halifax hair bundle. The independent Decimal review passed 221 comparisons. Source and numeric validation scripts are present. The geographic maps have not been reproduced and John Doe has not been identified.

The original supplement files and JOHNDOE-001 outputs must retain their bytes. Add a new milestone directory for new scientific results. Preserve corrections to interpretation explicitly.

## JOHNDOE-002: strongest next computational task

1. Create a separate data adapter that maps public supplement IDs and actual columns explicitly. Use the four comparison IDs rather than positional rows 5–7. Retain all original files.
2. Inspect the publicly linked raster inventory without automatically downloading its entire roughly 35 GB collection. Determine whether the actual sulfur mean/uncertainty layers and calibrated hydrogen layers are separately available. Record CRS, units, masks, version and cohort.
3. If the historical rasters cannot be obtained publicly, label any reconstructed surfaces as reconstructions. Do not present a new convenient model as a reproduction of the original.
4. Verify whether the sulfur uncertainty layer is variance or SD before assignment, and define the full prediction/measurement uncertainty budget. The released code mismatch alone does not establish what historical figures used.
5. Refit the complete geographic model with location-grouped or spatially blocked holdouts. Evaluate coverage as well as precision, and distinguish fixed-map calibration diagnostics from generalization.
6. Evaluate sensitivity to chronological mixing, marker dependence, geography outside the map, measurement precision and the 6 cm hydrogen observation.
7. Publish only bounded numerical conclusions supported by this replay; maintain a separate status for geographic assignments and identification.

The strongest investigative source task is to resolve the October 8/12 discovery-date conflict using the earliest independently dated police record and clarify whether the jersey was worn or packed. The public pages do not answer those questions.

## Communication boundary

No outreach is authorized by the repository work alone. If an inquiry becomes useful, first prepare a specific, courteous request for exact files or clarifications with the supporting evidence. Do not send it without the user's explicit authorization. Do not contact named potential matches or infer private identities from resemblance.

## Start commands

```bash
python scripts/verify_sources.py
python scripts/verify_independent.py
python scripts/analyze_profile.py --output /tmp/johndoe-profile-replay
```

Check GitHub main and CI history before continuing, since this handoff intentionally avoids guessing a future commit SHA.
