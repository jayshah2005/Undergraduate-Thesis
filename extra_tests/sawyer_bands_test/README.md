# Replicating Sawyer's early-season yellow bands in Baco

**Status:** extra analysis, not part of `ANALYSIS_PLAN.md`, kept apart from the main results pages
(`report_runs.py` does not read this folder). A companion to [`../red_edge_test/`](../red_edge_test/), using the
same pipeline. The plan below was written on 2026-12-07 before any code in this folder was run (not committed
first, at the user's choice). Results: [final_report.md](final_report.md) and [metrics.md](metrics.md).

Run from the repo root: `.venv/bin/python extra_tests/sawyer_bands_test/sawyer_bands_test.py` (a few minutes).

## Question

Do the two bands Sawyer et al. (2023) found most important before symptoms, 586 and 596 nm, detect virus
infection in this dataset's Baco leaves with whole field rows held out?

## Why

- Sawyer et al. (2023) imaged about 500 leaves of Cabernet franc and Cabernet Sauvignon (red-berried) with a
  Senop camera, 40 bands at 510–710 nm, at veraison (before symptoms) and at mid-ripening. Their random forest
  used each leaf's average spectrum; validation was stratified 5-fold over shuffled leaves (two leaves were
  imaged per vine, so one vine could sit in training and test). Binary infected vs healthy: 85.6% before
  symptoms, 87% after.
- Before symptoms, random-forest importance was dominated by 586 and 596 nm (yellow), for binary and
  multiclass models; after symptoms it moved to about 530, 600, 650 and 700 nm. The paper reports importance
  only, not whether infected leaves reflect more or less, so this test is two-sided. (Section 3.3.3 of the
  paper; read here from a summary of the full text, not verbatim.)
- Unlike the red-edge test, the bands come from someone else's paper, not from searching these leaves, so this
  is the cleanest confirmatory test available here.
- Baco is the only red variety here with enough healthy and infected leaves (248 leaves: 189 with a virus, 59
  healthy). Cab Franc, Sawyer's own cultivar, has too few healthy leaves.

## Hypothesis

In a red-berried variety, reflectance at 586 and 596 nm differs between virus-infected and healthy leaves
early in the season, consistently enough to predict infection on held-out rows. Direction not fixed in
advance (two-sided), but it must be the same on the training rows of every fold.

## Plan (fixed before running)

**Data.** Baco, FINAL 2026 labels, leaf-mean spectra from `helpers/data.py`. Healthy leaves per row: R1 3,
R2 8, R3 12, R4 21, R5 15 (59). R1 has only 3 healthy leaves, so its test-row score is close to meaningless.

**Folds.** Test row Rk, validation row R(k+1) (fold 5 validates on R1), the other 3 rows train.

**Tasks.** Primary: any virus vs healthy (189 + / 59 −; matches Sawyer's binary task). Secondary
(descriptive): red blotch vs not, leafroll vs not.

**Features (no others).** Primary: SNV leaf-mean reflectance (SNV over all 204 bands) at the bands nearest 586
and 596 nm, 2 features. Secondary: raw leaf-mean reflectance at the same two bands (closer to Sawyer's input).
Band centres used: 586.8 and 595.7 nm.

**Model.** The repo's logistic regression (`helpers/logreg.fit_with_validation`): standardised features,
class-balanced weights, C chosen on the validation row by class-balanced log-loss.

**Check first.** The 204-band logistic regression reproduces the repo's Baco numbers (red blotch 0.548,
leafroll 0.438).

**Report.**
- Balanced accuracy, AUC and AUPRC with the repo's 95% intervals (2000 resamples within row × class).
- Each test row alone.
- Infected − healthy (Cohen's d) at each band, on each fold's training rows and on each test row, and how many
  test rows go the same way as their training rows.
- Side by side with chance and the 204-band logistic regression.
- Shuffle null for the primary model: labels shuffled within each row 1000 times (seed 0), whole pipeline rerun;
  statistic balanced accuracy; p = (k + 1) / 1001.

## How to read the outcome (decided in advance)

Primary task (any virus vs healthy) with SNV features only; everything else is descriptive.

| outcome | criteria | reading |
|---|---|---|
| Signal holds | BA interval excludes 0.5; shuffle p < 0.05; each band has the same sign on every fold's training rows; test-row AUC > 0.5 on at least 4 of 5 rows | Sawyer's early-season yellow-band signal holds in a different red variety under row-held-out testing |
| Too small to tell | the same sign everywhere, but the BA interval includes 0.5 | possibly real but small; too few healthy Baco leaves to resolve it; the effect size sets the sample size |
| Does not transfer | chance, or the sign flips between folds | the published early-detection bands do not carry over to this setting; fits the thesis's main conclusion and helps explain the gap to Sawyer's 80–87% |

The result is reported whatever it is.

## Result (run 2026-12-07; full numbers in [final_report.md](final_report.md))

By the rule above: **Does not transfer.** Any virus vs healthy, SNV bands: BA 0.566 [0.509, 0.626] (interval
above 0.5), but AUC 0.504 [0.424, 0.588] is at chance, the shuffle test gives p = 0.192, and test-row AUC is
above 0.5 on only 3 of 5 rows. Both bands are lower in infected leaves on every fold's training rows, but the
test rows split (6 of 10 agree). Raw reflectance at the same bands scores below chance (BA 0.457). The 204-band
baseline reproduces the repo's numbers (red blotch 0.548, leafroll 0.438). The BA above 0.5 with an AUC at 0.5
comes from where the threshold falls, not from ranking infected leaves higher.

## Caveats

- Different variety: Baco Noir is a French-American hybrid, not a Cabernet.
- Timing: Baco was imaged around 12 August, roughly but not exactly Sawyer's pre-symptomatic stage.
- Few healthy leaves (59; 3 in R1), so intervals are wide and a null result is weaker than it looks.
- Sawyer's importance ranking may be inflated: shuffled folds could put leaves of one vine in training and test.
- Different camera and processing (Specim IQ, about 3 nm steps from 400 to 1000 nm, vs a 40-band Senop camera).
- A two-sided test is weaker than the red-edge test's predicted direction; the fold-consistency rule partly
  makes up for it.

## References

- Sawyer E, Laroche-Pinel E, Flasco M, Cooper ML, Corrales B, Fuchs M, Brillante L (2023). Phenotyping
  grapevine red blotch virus and grapevine leafroll-associated viruses before and after symptom expression
  through machine-learning analysis of hyperspectral images. *Frontiers in Plant Science* 14:1117869.
  https://doi.org/10.3389/fpls.2023.1117869
