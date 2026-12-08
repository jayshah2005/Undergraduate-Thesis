# Red-edge test for red blotch in white grapes: results

Extra analysis, kept apart from the main results; the plan, fixed before running, is in [README.md](README.md). Every score is on field rows the model never trained on (5 folds, one row each); brackets are 95% intervals from the same 2000 resamples as [RESULTS.md](../RESULTS.md). Chance: BA 0.5, AUC 0.5, AUPRC the share of infected leaves.

## Decision (primary: Chardonnay red blotch): **Signal holds**

- ✓ BA interval excludes 0.5
- ✓ shuffle p < 0.05 (p = 0.010)
- ✓ predicted direction (< 0) on the training rows of every fold, all 3 indices
- ✓ test-row AUC > 0.5 on at least 4 of 5 rows (5 of 5)
- ✓ Vidal's training-row differences go the same way (all < 0)
- paired BA difference against the 204-band model: +0.014 [-0.020, +0.049]

Band centres used for the indices (nm): R670 → 669.8, R700 → 699.6, R705 → 705.6, R720 → 720.5, R740 → 738.5, R750 → 750.5, R780 → 780.7, R790 → 789.7.

## Red blotch, Chardonnay (88 + / 162 −): primary

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.352 | 0.500 |
| red-edge model (5 features) | 0.611 [0.551, 0.667] | 0.519 [0.444, 0.596] | 0.613 [0.542, 0.680] |
| one band, chosen on training rows | 0.625 [0.566, 0.683] | 0.540 [0.468, 0.618] | 0.632 [0.559, 0.699] |
| logistic regression, 204 bands | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.566 [0.491, 0.637] |

Shuffle null (1000 shuffles within rows, whole pipeline rerun): BA median 0.513, 95th percentile 0.579; the real 0.611 gives p = 0.010.

Each test row alone, BA · AUC:

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| red-edge model (5 features) | 0.471 · 0.599 | 0.550 · 0.600 | 0.817 · 0.915 | 0.497 · 0.508 | 0.625 · 0.627 |
| one band, chosen on training rows | 0.471 · 0.612 | 0.583 · 0.590 | 0.804 · 0.896 | 0.497 · 0.535 | 0.662 · 0.608 |
| logistic regression, 204 bands | 0.494 · 0.595 | 0.450 · 0.527 | 0.790 · 0.890 | 0.507 · 0.455 | 0.700 · 0.630 |

Band the secondary model picked on each fold's training rows (nm): 711.6, 696.6, 705.6, 708.6, 711.6.

Infected − healthy, standardised (Cohen's d; predicted < 0 for red blotch in white grapes):

| index | train, Fold 1 (R1) | train, Fold 2 (R2) | train, Fold 3 (R3) | train, Fold 4 (R4) | train, Fold 5 (R5) | test row Fold 1 (R1) | test row Fold 2 (R2) | test row Fold 3 (R3) | test row Fold 4 (R4) | test row Fold 5 (R5) |
|---|---|---|---|---|---|---|---|---|---|---|
| REP | -0.76 | -0.48 | -0.60 | -0.85 | -0.75 | -0.44 | -0.52 | -1.89 | -0.11 | -0.33 |
| NDRE | -0.75 | -0.42 | -0.55 | -0.84 | -0.74 | -0.33 | -0.48 | -1.98 | -0.08 | -0.31 |
| R750/R705 | -0.67 | -0.39 | -0.53 | -0.81 | -0.67 | -0.32 | -0.42 | -1.84 | -0.01 | -0.31 |

## Red blotch, Vidal (173 + / 77 −): secondary (other white variety)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.692 | 0.500 |
| red-edge model (5 features) | 0.546 [0.482, 0.610] | 0.768 [0.719, 0.826] | 0.597 [0.530, 0.665] |
| one band, chosen on training rows | 0.560 [0.502, 0.619] | 0.756 [0.712, 0.812] | 0.605 [0.541, 0.669] |
| logistic regression, 204 bands | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.566 [0.492, 0.636] |

Each test row alone, BA · AUC:

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| red-edge model (5 features) | 0.632 · 0.614 | 0.590 · 0.613 | 0.527 · 0.626 | 0.507 · 0.612 | 0.537 · 0.592 |
| one band, chosen on training rows | 0.520 · 0.708 | 0.594 · 0.590 | 0.608 · 0.591 | 0.463 · 0.591 | 0.536 · 0.572 |
| logistic regression, 204 bands | 0.581 · 0.623 | 0.616 · 0.712 | 0.589 · 0.588 | 0.494 · 0.593 | 0.506 · 0.585 |

Band the secondary model picked on each fold's training rows (nm): 687.7, 687.7, 684.7, 684.7, 729.5.

Infected − healthy, standardised (Cohen's d; predicted < 0 for red blotch in white grapes):

| index | train, Fold 1 (R1) | train, Fold 2 (R2) | train, Fold 3 (R3) | train, Fold 4 (R4) | train, Fold 5 (R5) | test row Fold 1 (R1) | test row Fold 2 (R2) | test row Fold 3 (R3) | test row Fold 4 (R4) | test row Fold 5 (R5) |
|---|---|---|---|---|---|---|---|---|---|---|
| REP | -0.33 | -0.30 | -0.33 | -0.29 | -0.35 | -0.38 | -0.47 | -0.14 | -0.19 | -0.31 |
| NDRE | -0.39 | -0.31 | -0.34 | -0.36 | -0.45 | -0.36 | -0.60 | -0.26 | -0.26 | -0.29 |
| R750/R705 | -0.38 | -0.30 | -0.31 | -0.32 | -0.43 | -0.32 | -0.58 | -0.25 | -0.25 | -0.25 |

## Leafroll, Chardonnay (122 + / 128 −): negative control

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.488 | 0.500 |
| red-edge model (5 features) | 0.518 [0.459, 0.575] | 0.564 [0.505, 0.630] | 0.533 [0.463, 0.600] |
| one band, chosen on training rows | 0.532 [0.475, 0.590] | 0.548 [0.489, 0.612] | 0.501 [0.430, 0.571] |
| logistic regression, 204 bands | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.528 [0.458, 0.599] |

Each test row alone, BA · AUC:

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| red-edge model (5 features) | 0.498 · 0.576 | 0.485 · 0.526 | 0.609 · 0.683 | 0.350 · 0.273 | 0.522 · 0.535 |
| one band, chosen on training rows | 0.452 · 0.349 | 0.491 · 0.521 | 0.639 · 0.604 | 0.488 · 0.338 | 0.433 · 0.481 |
| logistic regression, 204 bands | 0.481 · 0.464 | 0.511 · 0.501 | 0.653 · 0.604 | 0.375 · 0.278 | 0.624 · 0.598 |

Band the secondary model picked on each fold's training rows (nm): 693.6, 699.6, 693.6, 693.6, 693.6.

Infected − healthy, standardised (Cohen's d; predicted < 0 for red blotch in white grapes):

| index | train, Fold 1 (R1) | train, Fold 2 (R2) | train, Fold 3 (R3) | train, Fold 4 (R4) | train, Fold 5 (R5) | test row Fold 1 (R1) | test row Fold 2 (R2) | test row Fold 3 (R3) | test row Fold 4 (R4) | test row Fold 5 (R5) |
|---|---|---|---|---|---|---|---|---|---|---|
| REP | +0.05 | -0.23 | -0.35 | -0.27 | -0.06 | -0.56 | -0.15 | -0.23 | +0.72 | -0.04 |
| NDRE | +0.01 | -0.20 | -0.31 | -0.25 | -0.06 | -0.50 | -0.08 | -0.36 | +0.70 | -0.09 |
| R750/R705 | +0.00 | -0.18 | -0.31 | -0.27 | -0.07 | -0.49 | -0.09 | -0.43 | +0.72 | -0.09 |
