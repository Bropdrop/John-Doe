# Scientific interpretation — JOHNDOE-001

## What the measured profile establishes

The released table contains 27 half-centimetre sections from one hair bundle. Our calculations reproduce descriptive changes along its reported length. The original study interprets this profile using North American isotope maps. Its southeastern-US and later central-Canadian/US-Midwest interpretation is prior work, not an original finding of this repository. [Bataille et al. 2022](https://doi.org/10.1371/journal.pone.0275902)

The chemical profile, an inference about geography, and a personal identification are three different evidentiary steps. This milestone completes a numerical audit of the first step and reviews reproducibility of the second. It makes no identification.

## Geography is conditional on the model

A normalized assignment surface describes geographic compatibility conditional on the measured markers, included map cells, reference population, covariance model and prior. A location omitted from the map cannot receive probability. Even if every included location is a poor absolute fit, normalization can still produce a visually compelling maximum.

The published paper acknowledges an omitted-country problem in one comparison case and reports that combined-marker assignments miss true origins more often than their nominal probabilities would suggest. These qualifications warrant calibration and coverage checks. They do not establish that all regional interpretation is wrong. The supplied code's exact training/evaluation relationships and uncertainty pathway are reviewed in `code_audit.txt`.

Independently assigning successive sections to compatible areas does not itself fit a continuous itinerary. A mandatory border crossing, specific city, nationality, birthplace or transport method is not established by our work.

## Food, water and other explanations

Sulfur, carbon and nitrogen are substantially influenced by dietary inputs; hydrogen integrates drinking water and dietary sources. Their changes are not four wholly independent witnesses to geography. A change of residence is a plausible mechanism, while changes in food or water sourcing at a single residence remain alternatives to evaluate. We have not fitted or verified any particular alternative explanation for this man. [Ehleringer et al. 2008](https://doi.org/10.1073/pnas.0712228105)

Our descriptive split shows more consistent S/C/N contrasts than a simple hydrogen mean shift. This is a statement about the chosen descriptors of these measurements, not a demonstration that hydrogen contains no geographic information. The 6 cm observation is retained in the original data and main calculation; its omission is separately labelled as a sensitivity experiment.

## Chronology

Hair length is the direct coordinate available in the public table. The Halifax researchers disclose that brittle dreadlocks complicated alignment and make the time mapping unusually uncertain. Their approximate one-centimetre-per-month scale is a visualization assumption.

The separate known-traveller study by Hu et al. fitted 1.5 cm per 30 days, found increasing temporal blur in more distal hair, and advised qualitative interpretation farther along the bundle. That result illustrates why a personal rate should not be assumed universal; it does not estimate this man's rate. [Hu et al. 2020](https://doi.org/10.3389/fevo.2020.568943)

The repository's 0.8, 1.0, 1.2 and 1.5 cm/month conversions are illustrative scenarios, not biological confidence limits. They exclude alignment, body-pool turnover and stopped-growth effects. No calendar dates are inferred by subtracting these scenarios from the recovery date.

## Preservation

Kootker et al. experimentally studied postmortem isotope and hair changes in a different setting. The hydrogen results are discussed in relation to cleaning sensitivity, and morphological degradation did not track isotope change reliably. Those observations motivate case-specific preservation checks; brittle hair alone demonstrates neither chemical contamination nor pristine chemistry. The conditions and donors in that experiment do not match this case. [Primary institutional PDF](https://www.clhc.nl/binaries/content/assets/projectsites/co-van-ledde-hulsebosch-center/publicaties/vu/2020---kootker-et-al---the-effects-of-decomposition-and-environment-on-antemortem-h-pb-sr-isotope-compositions-and-degradation-of-human-scalp-hair---actualistic-taphonomic-observations.pdf)

Useful future questions include whether repeated measurements, alternative cleaning, retained samples or other tissues constrain contamination and timing. No new laboratory examination has been performed.

## Statistical scope

- These are correlated sections of one bundle, not 27 independent subjects.
- Reported analytical SDs omit substantial uncertainty from geography, diet, chronology, preservation and reference sampling.
- The fixed 5 cm comparison was motivated by the article. It is distinct from the exploratory optimal split at 4.75 cm and is not a preregistered independent hypothesis test.
- Leave-one-section results and moved-boundary results are sensitivity ranges, not confidence intervals.
- The zero reported nitrogen SD is preserved and flagged. No inverse-variance weighting or artificial precision replacement is used.
- No statistical significance test, Bayes factor for travel, identity match or geographic exclusion is reported.

## Reporting inconsistencies

The article's main-text table references differ from supplement headings; some comparison-case numbering differs across sections; and its wording about normality and a Shapiro p-value is internally inconsistent. These are reporting issues worth resolving. They are not automatically evidence that the underlying measurements or figures are false. The computational concerns with material consequences are documented separately and carry explicit limitations.
