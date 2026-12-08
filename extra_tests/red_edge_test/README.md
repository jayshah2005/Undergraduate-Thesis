# Red-edge test for red blotch in white grapes

**Status:** extra analysis, not part of `ANALYSIS_PLAN.md`, and kept apart from the main results pages
(`report_runs.py` does not read this folder). Proposed by a lab member on 2026-12-07. The plan below was
written on 2026-12-07, before any code in this folder was run. Results: [final_report.md](final_report.md)
(the scores and the decision) and [metrics.md](metrics.md) (every other metric).

Run from the repo root: `.venv/bin/python extra_tests/red_edge_test/red_edge_test.py` (a few minutes; the intervals use the GPU).

## Question

Do a few red-edge features, fixed in advance, detect red blotch in Chardonnay leaves on held-out field rows?

## Why

- Variety is easy (0.937 balanced accuracy); disease within one variety is near chance, and pooled red blotch
  (0.676) does not beat a rule that only knows each variety's infection rate (0.706). See [RESULTS.md](../RESULTS.md).
- One lead: within Chardonnay, red blotch explains a small but significant share of the SNV spectrum
  (R² 0.069, p = 0.001), largest at 703 nm
  ([disease_class_signature](../spectral_analysis/PCA/disease_class_signature/)). Chardonnay red blotch is also
  the best within-variety task for logistic regression on 204 bands (0.597).
- PROSPECT-D traits fitted in the earlier model search (commit `fb310b9`, `model_search/metrics.md`, interim
  labels) put infected leaves 0.57 SD lower in chlorophyll in Chardonnay and 0.35 SD lower in Vidal, against
  +0.08 in Baco.
- In white cultivars red blotch shows as chlorosis rather than reddening; the PNW Plant Disease Handbook
  describes interveinal chlorosis in Chardonnay (Martin & Pscheidt). Reynard et al. (2018) report lower leaf
  chlorophyll and gas exchange in infected vines. Chlorophyll loss moves the red edge (about 680–750 nm) to
  shorter wavelengths, so red-edge features stand in for chlorophyll, which the camera does not measure.
- REP and NDRE were 2 of 18 vegetation indices in the 515-candidate search, but only bundled with the other 16.
  A small model with a predicted direction has not been run.

## Hypothesis

In white-grape leaves, red blotch lowers chlorophyll, which moves the red edge to shorter wavelengths and
flattens it: infected leaves have **lower** REP, NDRE and R750/R705 than healthy leaves of the same rows.

## Plan (fixed before running)

**Data.** Chardonnay, 250 leaves, FINAL 2026 labels. Red blotch positives per row: R1 26, R2 20, R3 13, R4 19,
R5 10 (88; AUPRC chance 0.352). R3 and R5 have so few positives that a true effect near 0.6 can still miss on
those rows. Leaf-mean reflectance from `helpers/data.py`.

**Folds.** The repo's row folds: test row Rk, validation row R(k+1) (fold 5 validates on R1), the other 3 rows
train.

**Primary model.** The decision table below applies to this model only.
- Features, no others:
  - REP = 700 + 40 × ((R670 + R780)/2 − R700) / (R740 − R700)
  - NDRE = (R790 − R720) / (R790 + R720)
  - R750 / R705
  - the first 2 principal components of 680–750 nm: leaf mean → SNV over all 204 bands (as the 703 nm
    finding was made) → keep 680–750 nm → PCA fitted on the training rows of each fold only.
- REP, NDRE and R750/R705 use raw leaf-mean reflectance at the band nearest each wavelength (the `band()`
  rule of the old `build_features.py`); all three are ratios, so a leaf's overall brightness cancels. The band
  centres used are printed in the report.
- Model: the repo's logistic regression (`helpers/logreg.fit_with_validation`): standardised features,
  class-balanced weights, C chosen on the validation row by class-balanced log-loss.

**Secondary model** (reported, does not decide anything). One band: on each fold's training rows only, the
band from 680 to 730 nm with the largest standardised difference between infected and healthy leaves (SNV leaf
means, as above), then logistic regression on that band alone. It tests the 703 nm peak without letting the
test row find it. The band each fold picked is reported.

**Predicted direction.** Checked per index, not from model coefficients (the three indices are strongly
correlated, so joint coefficients can flip; the PCs have no fixed sign): the standardised difference
infected − healthy of REP, NDRE and R750/R705, on each fold's training rows and on each test row. Predicted: < 0.

**Scores.**
- Balanced accuracy (P ≥ 0.5), AUC and AUPRC on all 5 test rows together, with the repo's 95% intervals
  (2000 resamples of leaves within row × class, drawn on the GPU; the same resamples as `RESULTS.md`).
- Paired difference against the 204-band logistic regression on the same resamples. Check first: this
  pipeline reproduces that model's 0.597 BA and 0.467 AUPRC.
- Balanced accuracy and AUC on each test row alone.

**Shuffle null.** Labels shuffled within each row (which keeps each row's disease rate), 1000 times, seed 0;
the whole fold pipeline reruns on each (C selection and the in-fold PCA included). Statistic: balanced
accuracy. p = (k + 1) / 1001, k = shuffles scoring at least the real model.

**Controls.** The same frozen recipe on Vidal red blotch (the other white variety; secondary, AUPRC chance
0.692) and on Chardonnay leafroll (negative control: no effect expected).

## How to read the outcome (decided in advance)

| outcome | criteria (primary model, Chardonnay red blotch) | reading |
|---|---|---|
| Signal holds | BA interval excludes 0.5; shuffle p < 0.05; the predicted direction holds on the training rows of every fold; test-row AUC > 0.5 on at least 4 of 5 rows; Vidal's training-row differences go the same way | a small, consistent chlorophyll-loss signal in red blotch-infected white-grape leaves, visible this early in the season |
| Red edge is enough | above chance, and the paired difference against the 204-band model includes 0 | nearly all usable signal sits in a few red-edge numbers; a cheap red-edge sensor would do as well (equally weakly) |
| Too small to tell | the predicted direction, but the BA interval includes 0.5 | possibly real but too small for 250 leaves; the effect size sets the sample size for a new season |
| No signal | chance, or the wrong direction | the 703 nm peak was most likely a by-product of searching 204 bands; this strengthens the negative conclusion |

The result is reported whatever it is.

## Result (run 2026-12-07; full numbers in [final_report.md](final_report.md))

By the rule above the primary result is **Signal holds**: BA 0.611 [0.551, 0.667], AUPRC 0.519 (chance 0.352),
shuffle p = 0.010, all three indices lower in infected leaves on every training set and every test row. It also
meets **Red edge is enough**: against the 204-band logistic regression the paired BA difference is +0.014
[−0.020, +0.049], so five red-edge numbers do as well as all 204 bands. Read it with these, written after the run:

- **One row carries most of it.** Test row R3 scores 0.817 BA (AUC 0.915, d ≈ −1.9); R1 and R4 are at chance
  on BA (0.471, 0.497), and R4's AUC (0.508) only just passes the 4-of-5-rows rule. The intervals resample
  leaves within rows, so they understate the spread between rows (0.47–0.82).
- **Co-infection in R3** (descriptive, outside the plan). In Chardonnay, 50 of the 88 red blotch leaves also
  have leafroll; in R3, 12 of 13. So the R3 effect may come from both viruses together rather than red blotch
  alone. Fittingly, the leafroll control is at chance on score (0.518) but its red-edge differences lean
  negative too (−0.2 to −0.35 on 4 of 5 training sets).
- **Vidal agrees on direction, not on score.** Every difference is negative, train and test, but its BA
  interval includes 0.5 (0.546 [0.482, 0.610]).
- **The one-band model** (secondary) picked 697–712 nm on every fold from the training rows alone, around the
  703 nm peak, and scored 0.625.
- The plan was written in this folder before the run, but was not committed separately first.

## Caveats

- Not an independent test: the hypothesis came from these leaves, and REP and NDRE were used inside the old
  search. A positive result means the exploratory signal survives a strict re-test, not confirmation; that
  needs new leaves.
- Small sample: 10–26 infected leaves per test row, so intervals are wide.
- Not specific to red blotch: leaf age, nutrients, water stress or leafroll can also lower chlorophyll.
- Not a diagnostic: even about 0.6 balanced accuracy misclassifies about 4 leaves in 10.

## If it holds up

- Re-image the same Chardonnay and Vidal vines later in the season (late September or October), when symptoms
  develop, and check whether the effect grows.
- Take 3 to 5 leaves per vine and score per vine.
- Measure chlorophyll directly (SPAD meter or extraction) on the imaged leaves.
- Plan the sample size from the measured effect (about 100 healthy and 100 infected leaves for 80% power if
  the true effect is d ≈ 0.4).

## References

- Sawyer E, Laroche-Pinel E, Flasco M, Cooper ML, Corrales B, Fuchs M, Brillante L (2023). Phenotyping
  grapevine red blotch virus and grapevine leafroll-associated viruses before and after symptom expression
  through machine-learning analysis of hyperspectral images. *Frontiers in Plant Science* 14:1117869.
  https://doi.org/10.3389/fpls.2023.1117869
- Martin R, Pscheidt J. Grape (Vitis spp.): Grapevine red blotch disease. *Pacific Northwest Plant Disease
  Management Handbook*. https://pnwhandbooks.org/plantdisease/host-disease/grape-vitis-spp-grapevine-red-blotch-
- Reynard J-S et al. (2018). Grapevine red blotch virus: absence in Swiss vineyards and analysis of potential
  detrimental effect on viticultural performance. https://agris.fao.org/search/ru/records/65dfb41a0f3e94b9e5db83f3
  (abstract read; full text not checked).
