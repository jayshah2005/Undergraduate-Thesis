# Pooled red blotch: the variety rule plus red-edge features

**Status:** extra analysis, not part of `ANALYSIS_PLAN.md`, kept apart from the main results pages
(`report_runs.py` does not read this folder). It builds on [`../red_edge_test/`](../red_edge_test/). The plan
below was written on 2026-12-07 before any code in this folder was run (not committed first, at the user's
choice). Results: [final_report.md](final_report.md) and [metrics.md](metrics.md).

Run from the repo root: `.venv/bin/python extra_tests/rule_plus_red_edge/rule_plus_red_edge.py` (a few minutes).

## Question

On pooled red blotch (all 998 leaves), does adding red-edge features to the leaf's variety beat the
variety-only rule?

## Why

- Pooled red blotch is the task closest to 0.70: the best CNN chosen on validation scores 0.676 (one model) or
  0.702 (each row's own choice), but the variety-only rule, which knows nothing about a leaf except its
  variety's infection rate, scores 0.706 BA and 0.853 AUPRC. So far no model shows disease signal beyond the
  variety on this task ([RESULTS.md](../RESULTS.md)).
- The red-edge test found lower REP, NDRE and R750/R705 in infected Chardonnay leaves on held-out rows, the
  same direction in Vidal, and nothing in Baco's chlorophyll traits.
- A model given the variety explicitly, plus red-edge features whose effect can differ by variety, separates
  the two sources: whatever it adds over the variety alone is spectral disease signal.

## Plan (fixed before running)

**Data.** All 998 leaves, FINAL 2026 labels, red blotch (637 + / 361 −). Leaf-mean reflectance from
`helpers/data.py`. Folds: test row Rk of every variety, validation row R(k+1) (fold 5 validates on R1), the
other 3 rows train.

**Primary model.** The repo's logistic regression (`helpers/logreg.fit_with_validation`: standardised
features, class-balanced weights, C chosen on the validation row by class-balanced log-loss) on 16 features:
- 4 variety indicators (Baco, Cab Franc, Chardonnay, Vidal);
- REP, NDRE and R750/R705 (formulas and band rule as in `red_edge_test/`, raw leaf-mean reflectance), each
  multiplied by each variety indicator (12 features), so every variety gets its own red-edge slope.

**Controls.**
- The variety-only rule (each leaf scored with its variety's red blotch rate on the training rows), as on
  `RESULTS.md`.
- Variety-only logistic regression: the same recipe on the 4 variety indicators alone. The difference
  primary − this isolates what the red-edge features add.

**Scores.** BA (P ≥ 0.5), AUPRC and AUC with the repo's 95% intervals (the same 2000 resamples as
`RESULTS.md`); paired differences against the rule and against the variety-only logistic regression; each test
row alone; BA per variety. Check first: the rule reproduces 0.706 BA and 0.853 AUPRC.

**Shuffle null.** Red blotch labels shuffled within each variety × row 1000 times (seed 0), which keeps every
variety's infection rate per row, so only the red-edge part can be destroyed; the whole primary pipeline
reruns on each. Statistic: BA. p = (k + 1) / 1001.

**Secondary (descriptive).** The same recipe on Baco + Chardonnay + Vidal (red blotch trained without Cab
Franc; rule 0.619 on RESULTS.md).

## How to read the outcome (decided in advance)

| outcome | criteria (primary model, all 998 leaves) | reading |
|---|---|---|
| Beats the rule | paired BA difference against the rule has its interval above 0, and shuffle p < 0.05 | red-edge features add disease signal beyond the variety; the pooled score is no longer only variety |
| Adds over variety, not over the rule | interval against the variety-only logistic regression above 0 and p < 0.05, but the interval against the rule includes 0 | a real spectral contribution, too small to beat the rule's calibration |
| No gain | neither interval above 0, or p ≥ 0.05 | the pooled task stays a variety task; the red-edge signal is too small to show at this scale |

The result is reported whatever it is.

## Result (run 2026-12-07; full numbers in [final_report.md](final_report.md))

By the rule above: **No gain**, though close. All 998 leaves: BA 0.717 [0.700, 0.734] against the rule's 0.706;
paired difference +0.012 [−0.006, +0.028], whose interval includes 0. The shuffle test (labels shuffled within
variety × row) gives p = 0.002, so the red-edge features do carry information beyond the variety, and the
descriptive AUPRC (+0.009 [+0.001, +0.019]) and AUC (+0.023 [+0.010, +0.036]) differences against the rule are
above 0. Within each variety the model reaches only 0.54–0.55 BA. On Baco + Chardonnay + Vidal (descriptive):
0.641 against the rule's 0.619. The rule's interval has zero width: every resample keeps each row's class
counts, and the rule gives a whole variety one score, so its BA never changes; the paired difference carries
the uncertainty.

## Caveats

- Not independent of the red-edge test: the features were chosen from these leaves' Chardonnay signal.
- The red-edge effect sat mostly in one Chardonnay row (R3), where red blotch and leafroll overlap.
- BA at P ≥ 0.5 depends on calibration; AUPRC and AUC are reported beside it.
