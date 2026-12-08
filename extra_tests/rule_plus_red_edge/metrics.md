# Pooled red blotch, rule plus red edge: every metric

Same leaves, folds and resamples as [final_report.md](final_report.md). A leaf is called infected at P ≥ 0.5.

## Red blotch, all 998 leaves: primary

| model | bal_acc | auc | auprc | accuracy | sensitivity | specificity | precision | f1 |
|---|---|---|---|---|---|---|---|---|
| variety + red-edge (16 features) | 0.717 [0.700, 0.734] | 0.787 [0.774, 0.801] | 0.862 [0.854, 0.872] | 0.694 [0.677, 0.710] | 0.634 [0.612, 0.655] | 0.801 [0.773, 0.825] | 0.849 [0.830, 0.866] | 0.726 [0.709, 0.742] |
| variety-only logistic regression | 0.706 [0.706, 0.706] | 0.757 [0.757, 0.757] | 0.851 [0.851, 0.851] | 0.690 [0.690, 0.690] | 0.650 [0.650, 0.650] | 0.762 [0.762, 0.762] | 0.828 [0.828, 0.828] | 0.728 [0.728, 0.728] |
| variety-only rule | 0.706 [0.706, 0.706] | 0.764 [0.764, 0.764] | 0.853 [0.853, 0.853] | 0.690 [0.690, 0.690] | 0.650 [0.650, 0.650] | 0.762 [0.762, 0.762] | 0.828 [0.828, 0.828] | 0.728 [0.728, 0.728] |

| model | TP | FN | FP | TN |
|---|---|---|---|---|
| variety + red-edge (16 features) | 404 | 233 | 72 | 289 |
| variety-only logistic regression | 414 | 223 | 86 | 275 |
| variety-only rule | 414 | 223 | 86 | 275 |

## Red blotch, Baco + Chardonnay + Vidal: secondary

| model | bal_acc | auc | auprc | accuracy | sensitivity | specificity | precision | f1 |
|---|---|---|---|---|---|---|---|---|
| variety + red-edge (16 features) | 0.641 [0.618, 0.662] | 0.690 [0.670, 0.709] | 0.698 [0.673, 0.726] | 0.646 [0.623, 0.667] | 0.725 [0.694, 0.755] | 0.557 [0.526, 0.588] | 0.648 [0.629, 0.667] | 0.684 [0.663, 0.704] |
| variety-only logistic regression | 0.619 [0.619, 0.619] | 0.636 [0.636, 0.636] | 0.623 [0.623, 0.623] | 0.628 [0.628, 0.628] | 0.778 [0.778, 0.778] | 0.460 [0.460, 0.460] | 0.618 [0.618, 0.618] | 0.689 [0.689, 0.689] |
| variety-only rule | 0.619 [0.619, 0.619] | 0.650 [0.650, 0.650] | 0.650 [0.650, 0.650] | 0.628 [0.628, 0.628] | 0.778 [0.778, 0.778] | 0.460 [0.460, 0.460] | 0.618 [0.618, 0.618] | 0.689 [0.689, 0.689] |

| model | TP | FN | FP | TN |
|---|---|---|---|---|
| variety + red-edge (16 features) | 287 | 109 | 156 | 196 |
| variety-only logistic regression | 308 | 88 | 190 | 162 |
| variety-only rule | 308 | 88 | 190 | 162 |
