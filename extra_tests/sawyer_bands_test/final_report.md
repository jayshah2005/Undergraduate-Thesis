# Sawyer's yellow bands in Baco: results

Extra analysis, kept apart from the main results; the plan, fixed before running, is in [README.md](README.md). Scores are on field rows the model never trained on; brackets are 95% intervals from 2000 resamples of leaves within row × class. Chance: BA 0.5, AUC 0.5, AUPRC the share of infected leaves.

## Decision (primary: any virus vs healthy, SNV bands): **Does not transfer**

- ✓ BA interval excludes 0.5
- ✗ shuffle p < 0.05 (p = 0.192)
- ✓ each band has the same sign on every fold's training rows
- ✗ test-row AUC > 0.5 on at least 4 of 5 rows (3 of 5)

Band centres used (nm): 586 → 586.8, 596 → 595.7.

## Any virus vs healthy, Baco (189 + / 59 −): primary

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.762 | 0.500 |
| SNV, 586 + 596 nm | 0.566 [0.509, 0.626] | 0.736 [0.701, 0.786] | 0.504 [0.424, 0.588] |
| raw reflectance, 586 + 596 nm | 0.457 [0.388, 0.524] | 0.696 [0.660, 0.744] | 0.382 [0.298, 0.468] |
| logistic regression, 204 bands | 0.516 [0.452, 0.581] | 0.798 [0.761, 0.841] | 0.523 [0.451, 0.597] |

Shuffle null (1000 shuffles within rows, whole pipeline rerun): BA median 0.483, 95th percentile 0.608; the real 0.566 gives p = 0.192.

Each test row alone, BA · AUC (R1 has 3 healthy leaves):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| SNV, 586 + 596 nm | 0.479 · 0.603 | 0.506 · 0.464 | 0.472 · 0.361 | 0.594 · 0.578 | 0.467 · 0.507 |
| raw reflectance, 586 + 596 nm | 0.241 · 0.191 | 0.613 · 0.491 | 0.556 · 0.491 | 0.397 · 0.463 | 0.514 · 0.497 |
| logistic regression, 204 bands | 0.518 · 0.461 | 0.473 · 0.491 | 0.458 · 0.394 | 0.535 · 0.552 | 0.481 · 0.476 |

Infected − healthy, SNV, standardised (Cohen's d); test rows with the training rows' sign: 6 of 10:

| band | train, Fold 1 (R1) | train, Fold 2 (R2) | train, Fold 3 (R3) | train, Fold 4 (R4) | train, Fold 5 (R5) | test row Fold 1 (R1) | test row Fold 2 (R2) | test row Fold 3 (R3) | test row Fold 4 (R4) | test row Fold 5 (R5) |
|---|---|---|---|---|---|---|---|---|---|---|
| 586 nm | -0.05 | -0.50 | -0.51 | -0.07 | -0.03 | -0.45 | +0.27 | +0.28 | -0.49 | -0.20 |
| 596 nm | -0.06 | -0.50 | -0.52 | -0.04 | -0.05 | -0.36 | +0.28 | +0.30 | -0.54 | -0.20 |

## Red blotch, Baco (135 + / 113 −): secondary

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.544 | 0.500 |
| SNV, 586 + 596 nm | 0.551 [0.506, 0.598] | 0.587 [0.542, 0.651] | 0.552 [0.493, 0.609] |
| raw reflectance, 586 + 596 nm | 0.537 [0.477, 0.595] | 0.544 [0.496, 0.607] | 0.493 [0.420, 0.563] |
| logistic regression, 204 bands | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.526 [0.453, 0.595] |

Each test row alone, BA · AUC (R1 has 3 healthy leaves):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| SNV, 586 + 596 nm | 0.512 · 0.648 | 0.425 · 0.498 | 0.565 · 0.528 | 0.620 · 0.658 | 0.481 · 0.575 |
| raw reflectance, 586 + 596 nm | 0.576 · 0.516 | 0.487 · 0.437 | 0.556 · 0.544 | 0.460 · 0.486 | 0.537 · 0.446 |
| logistic regression, 204 bands | 0.521 · 0.615 | 0.490 · 0.476 | 0.523 · 0.428 | 0.620 · 0.651 | 0.524 · 0.489 |

Infected − healthy, SNV, standardised (Cohen's d); test rows with the training rows' sign: 8 of 10:

| band | train, Fold 1 (R1) | train, Fold 2 (R2) | train, Fold 3 (R3) | train, Fold 4 (R4) | train, Fold 5 (R5) | test row Fold 1 (R1) | test row Fold 2 (R2) | test row Fold 3 (R3) | test row Fold 4 (R4) | test row Fold 5 (R5) |
|---|---|---|---|---|---|---|---|---|---|---|
| 586 nm | -0.28 | -0.44 | -0.27 | -0.12 | -0.10 | -0.41 | +0.25 | -0.14 | -0.48 | -0.30 |
| 596 nm | -0.28 | -0.43 | -0.27 | -0.12 | -0.11 | -0.43 | +0.25 | -0.12 | -0.49 | -0.29 |

## Leafroll, Baco (107 + / 141 −): secondary

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.431 | 0.500 |
| SNV, 586 + 596 nm | 0.444 [0.399, 0.494] | 0.397 [0.371, 0.447] | 0.404 [0.362, 0.448] |
| raw reflectance, 586 + 596 nm | 0.484 [0.425, 0.545] | 0.409 [0.363, 0.484] | 0.421 [0.355, 0.489] |
| logistic regression, 204 bands | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.468 [0.402, 0.538] |

Each test row alone, BA · AUC (R1 has 3 healthy leaves):

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| SNV, 586 + 596 nm | 0.534 · 0.598 | 0.560 · 0.436 | 0.289 · 0.248 | 0.325 · 0.345 | 0.521 · 0.578 |
| raw reflectance, 586 + 596 nm | 0.467 · 0.450 | 0.585 · 0.539 | 0.471 · 0.377 | 0.613 · 0.507 | 0.425 · 0.453 |
| logistic regression, 204 bands | 0.463 · 0.578 | 0.490 · 0.483 | 0.432 · 0.452 | 0.375 · 0.357 | 0.536 · 0.522 |

Infected − healthy, SNV, standardised (Cohen's d); test rows with the training rows' sign: 8 of 10:

| band | train, Fold 1 (R1) | train, Fold 2 (R2) | train, Fold 3 (R3) | train, Fold 4 (R4) | train, Fold 5 (R5) | test row Fold 1 (R1) | test row Fold 2 (R2) | test row Fold 3 (R3) | test row Fold 4 (R4) | test row Fold 5 (R5) |
|---|---|---|---|---|---|---|---|---|---|---|
| 586 nm | +0.36 | -0.08 | -0.05 | +0.28 | +0.22 | +0.37 | +0.11 | +0.91 | -0.54 | +0.10 |
| 596 nm | +0.38 | -0.07 | -0.05 | +0.30 | +0.21 | +0.37 | +0.14 | +0.92 | -0.58 | +0.15 |
