# Halifax Airport John Doe — public evidence research

**JOHNDOE-001: source preservation, descriptive hair-profile replay, and reproducibility audit.**

This repository studies public evidence concerning the unidentified man found near Halifax International Airport in October 2004. It contains no identification claim and is not an official police investigation.

## Current findings

- The live Canada’s Missing page presents case **2014031015** as unidentified. Its page modification date is **2023-05-10**; its displayed “As of” date is not evidence of a new investigative update.
- The original RCMP appeal and national case record disagree about the discovery date: **October 8 versus October 12, 2004**. Their police references also differ: **RCMP 2004-3757** and **Halifax Regional Police 2011-55984**. The reason is unknown. These differences do not establish wrongdoing or investigative failure.
- All **27 released hair sections** were independently plotted and recalculated. The sections come from one hair bundle. Sulfur, carbon and nitrogen show a consistent descriptive difference across the tested comparison choices; hydrogen is more sensitive to the split and the 6 cm observation.
- A separate **60-digit Decimal calculation passed 221 comparisons** against the numerical output.
- The published geographic scripts have data/schema mismatches and missing inputs. A substantive variance-versus-standard-deviation mismatch is confirmed in their written uncertainty pathway. Its presence in the original published rasters is **unverified**.
- **Geographic maps have not been reproduced. No identity, nationality, mandatory border crossing or new geographic lead is established.**

Read [the results](docs/RESULTS.md), [the validation record](docs/VALIDATION.md), [the case-source ledger](analysis/CASE_RECORD.md), and [the detailed code audit](code_audit.txt).

![Independent plot of the released measurements](results/JOHNDOE-001/hair_profile.png)

## Reproduce the bounded numerical work

The checks and calculations use Python's standard library and make no network calls:

```bash
python scripts/verify_sources.py
python scripts/analyze_profile.py --output /tmp/johndoe-profile-replay
python scripts/verify_independent.py
```

To regenerate the figure, install the optional plotting dependency in your own environment and run:

```bash
python -m pip install -r requirements-plot.txt
python scripts/analyze_profile.py --plot
```

The original R scripts are retained for inspection. They are **not executed** by these commands or by CI. Reproducing the geographic model requires additional work described in [the next milestone](docs/NEXT_SESSION.md).

## Evidence layout

| Location | Purpose |
|---|---|
| `sources/` | Original journal supplements and retained public case-page snapshots |
| `audit_sources/` | Pinned dependency sources and documentation used in the static audit |
| `preservation_manifest.json` | SHA-256 and byte lengths for the preserved source files |
| `source_manifest.json` | Journal retrieval URLs and timestamps |
| `supplemental_manifest_status.json` | Police-page provenance and claim locations |
| `analysis/` | Protocol, source ledger and independent review |
| `scripts/` | Portable descriptive analysis and independent checks |
| `results/JOHNDOE-001/` | Frozen numerical results and regenerated figures |
| `docs/` | Findings, progress, validation and continuation instructions |

Research checkpoint: **2 December 2026, America/Halifax**. Retrieval timestamps are recorded in UTC, including 3 December UTC where applicable.

## Attribution and scope

The principal prior work is Bataille, Ammer, Bhuiyan, Chartrand, St-Jean and Bowen (2022), [*Multi-isotopes in human hair: A tool to initiate cross-border collaboration in international cold-cases*](https://doi.org/10.1371/journal.pone.0275902), PLOS ONE 17(10), e0275902. Their travel interpretation is prior published work; it is not a discovery claimed by this project.

See [THIRD_PARTY.md](THIRD_PARTY.md) for source attribution and licenses. New analytical code is MIT-licensed. Third-party evidence and software retain their own rights and licenses.

Public case-page preservation removes one transient anonymous form-state value; the original hash and exact transformation are recorded. Case evidence text is unchanged. Journal measurement and script files are byte-for-byte originals.
