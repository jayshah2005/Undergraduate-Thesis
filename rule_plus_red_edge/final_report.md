# Pooled red blotch: the variety rule plus red-edge features: results

Extra analysis, kept apart from the main results; the plan, fixed before running, is in [README.md](README.md). Scores are on field rows the model never trained on; brackets are 95% intervals from the same 2000 resamples as [RESULTS.md](../RESULTS.md).

## Decision (primary: all 998 leaves): **No gain**

- BA − rule: +0.012 [-0.006, +0.028]
- BA − variety-only logistic regression: +0.012 [-0.006, +0.028]
- shuffle p = 0.002
- AUPRC − rule (descriptive): +0.009 [+0.001, +0.019]
- AUC − rule (descriptive): +0.023 [+0.010, +0.036]

## Red blotch, all 998 leaves (637 + / 361 −): primary

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |
| variety + red-edge (16 features) | 0.717 [0.700, 0.734] | 0.862 [0.854, 0.872] | 0.787 [0.774, 0.801] |
| variety-only logistic regression | 0.706 [0.706, 0.706] | 0.851 [0.851, 0.851] | 0.757 [0.757, 0.757] |
| variety-only rule | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] |

Shuffle null (1000 shuffles within variety × row, whole pipeline rerun): BA median 0.706, 95th percentile 0.709; the real 0.717 gives p = 0.002.

Each test row alone, BA:

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| variety + red-edge (16 features) | 0.674 | 0.707 | 0.769 | 0.690 | 0.736 |
| variety-only logistic regression | 0.674 | 0.680 | 0.769 | 0.667 | 0.746 |
| variety-only rule | 0.674 | 0.680 | 0.769 | 0.667 | 0.746 |

Within each variety, BA (the rule and the variety-only model give every leaf of a variety the same score, so they sit at exactly 0.500 here):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| variety + red-edge (16 features) | 0.542 | 0.500 | 0.548 | 0.547 |
| variety-only logistic regression | 0.500 | 0.500 | 0.500 | 0.500 |
| variety-only rule | 0.500 | 0.500 | 0.500 | 0.500 |

## Red blotch, Baco + Chardonnay + Vidal (396 + / 352 −): secondary

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |
| variety + red-edge (16 features) | 0.641 [0.618, 0.662] | 0.698 [0.673, 0.726] | 0.690 [0.670, 0.709] |
| variety-only logistic regression | 0.619 [0.619, 0.619] | 0.623 [0.623, 0.623] | 0.636 [0.636, 0.636] |
| variety-only rule | 0.619 [0.619, 0.619] | 0.650 [0.650, 0.650] | 0.650 [0.650, 0.650] |

Each test row alone, BA:

| model | Fold 1 (R1) | Fold 2 (R2) | Fold 3 (R3) | Fold 4 (R4) | Fold 5 (R5) |
|---|---|---|---|---|---|
| variety + red-edge (16 features) | 0.610 | 0.590 | 0.702 | 0.600 | 0.683 |
| variety-only logistic regression | 0.587 | 0.589 | 0.691 | 0.571 | 0.666 |
| variety-only rule | 0.587 | 0.589 | 0.691 | 0.571 | 0.666 |

Within each variety, BA (the rule and the variety-only model give every leaf of a variety the same score, so they sit at exactly 0.500 here):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| variety + red-edge (16 features) | 0.541 | 0.577 | 0.510 |
| variety-only logistic regression | 0.500 | 0.500 | 0.500 |
| variety-only rule | 0.500 | 0.500 | 0.500 |
