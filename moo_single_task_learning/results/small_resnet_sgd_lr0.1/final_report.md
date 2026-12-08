# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 0.0005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.1`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.372 [0.354, 0.390] | 0.466 [0.451, 0.486] | 0.662 [0.650, 0.675] | 0.415 · 0.433 | 0.410 · 0.690 | 0.505 · 0.616 | 0.250 · 0.400 | 0.285 · 0.330 |
| **six-head small ResNet, SGD, MGDA** | 0.847 [0.832, 0.863] | 0.899 [0.884, 0.915] | 0.954 [0.948, 0.960] | 0.670 · 0.728 | 0.870 · 0.938 | 0.980 · 0.991 | 0.910 · 0.953 | 0.805 · 0.936 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.781 [0.763, 0.798] | 0.762 [0.744, 0.782] | 0.889 [0.878, 0.900] | 0.565 · 0.621 | 0.830 · 0.884 | 0.990 · 0.997 | 0.740 · 0.913 | 0.780 · 0.869 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.785 [0.768, 0.803] | 0.894 [0.876, 0.910] | 0.947 [0.939, 0.955] | 0.680 · 0.738 | 0.935 · 0.986 | 0.960 · 0.950 | 0.515 · 0.904 | 0.835 · 0.966 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.856 [0.842, 0.869] | 0.909 [0.896, 0.921] | 0.955 [0.948, 0.960] | 0.515 · 0.523 | 0.950 · 0.987 | 0.985 · 1.000 | 0.905 · 0.941 | 0.925 · 0.952 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.863 [0.850, 0.876] | 0.876 [0.862, 0.889] | 0.948 [0.941, 0.954] | 0.675 · 0.618 | 0.950 · 0.969 | 0.990 · 0.999 | 0.790 · 0.958 | 0.910 · 0.961 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.869 [0.853, 0.885] | 0.877 [0.862, 0.893] | 0.946 [0.939, 0.953] | 0.615 · 0.608 | 0.965 · 0.986 | 0.990 · 0.999 | 0.910 · 0.956 | 0.865 · 0.904 |
| **six-head small ResNet, SGD, UPGrad** | 0.877 [0.863, 0.892] | 0.950 [0.942, 0.958] | 0.977 [0.974, 0.981] | 0.620 · 0.746 | 0.990 · 0.995 | 0.990 · 1.000 | 0.915 · 0.961 | 0.870 · 0.979 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.552 [0.552, 0.552] | 0.395 [0.383, 0.418] | 0.565 [0.558, 0.573] | 0.500 · 0.430 | 0.500 · 0.427 | 0.500 · 0.372 | 0.500 · 0.250 | 0.500 · 0.314 |
| **six-head small ResNet, SGD, MGDA** | 0.617 [0.603, 0.631] | 0.497 [0.474, 0.528] | 0.675 [0.657, 0.691] | 0.668 · 0.557 | 0.688 · 0.619 | 0.500 · 0.572 | 0.525 · 0.271 | 0.583 · 0.401 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.617 [0.597, 0.635] | 0.491 [0.464, 0.523] | 0.653 [0.636, 0.669] | 0.496 · 0.561 | 0.678 · 0.590 | 0.519 · 0.403 | 0.562 · 0.237 | 0.619 · 0.396 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.632 [0.614, 0.649] | 0.459 [0.442, 0.484] | 0.670 [0.652, 0.686] | 0.592 · 0.475 | 0.717 · 0.598 | 0.575 · 0.605 | 0.537 · 0.314 | 0.624 · 0.360 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.631 [0.616, 0.646] | 0.462 [0.441, 0.492] | 0.654 [0.637, 0.669] | 0.547 · 0.479 | 0.701 · 0.653 | 0.500 · 0.468 | 0.496 · 0.234 | 0.683 · 0.402 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.636 [0.620, 0.651] | 0.490 [0.467, 0.519] | 0.665 [0.647, 0.682] | 0.658 · 0.548 | 0.693 · 0.623 | 0.495 · 0.328 | 0.535 · 0.225 | 0.687 · 0.438 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.645 [0.628, 0.660] | 0.486 [0.463, 0.517] | 0.681 [0.664, 0.696] | 0.656 · 0.557 | 0.699 · 0.556 | 0.500 · 0.531 | 0.543 · 0.285 | 0.702 · 0.423 |
| **six-head small ResNet, SGD, UPGrad** | 0.640 [0.622, 0.660] | 0.474 [0.447, 0.511] | 0.671 [0.655, 0.686] | 0.692 · 0.552 | 0.678 · 0.603 | 0.553 · 0.503 | 0.582 · 0.199 | 0.675 · 0.410 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.601 · 0.514 | 0.546 · 0.515 | 0.487 · 0.136 |
| **six-head small ResNet, SGD, MGDA** | 0.572 · 0.536 | 0.461 · 0.528 | 0.496 · 0.118 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.573 · 0.527 | 0.514 · 0.547 | 0.541 · 0.130 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.598 · 0.456 | 0.461 · 0.510 | 0.494 · 0.122 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.608 · 0.510 | 0.545 · 0.559 | 0.539 · 0.161 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.604 · 0.507 | 0.468 · 0.532 | 0.496 · 0.111 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.621 · 0.475 | 0.481 · 0.522 | 0.496 · 0.102 |
| **six-head small ResNet, SGD, UPGrad** | 0.507 · 0.435 | 0.518 · 0.540 | 0.496 · 0.107 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.545 [0.545, 0.545] | 0.322 [0.309, 0.343] | 0.572 [0.565, 0.579] | 0.500 · 0.400 | 0.500 · 0.320 | 0.500 · 0.279 | 0.500 · 0.186 | 0.500 · 0.259 |
| **six-head small ResNet, SGD, MGDA** | 0.668 [0.655, 0.681] | 0.486 [0.463, 0.518] | 0.754 [0.738, 0.768] | 0.760 · 0.553 | 0.779 · 0.612 | 0.500 · 0.562 | 0.565 · 0.267 | 0.633 · 0.387 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.656 [0.636, 0.673] | 0.460 [0.433, 0.495] | 0.713 [0.699, 0.727] | 0.579 · 0.546 | 0.764 · 0.588 | 0.491 · 0.265 | 0.575 · 0.225 | 0.690 · 0.396 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.677 [0.660, 0.695] | 0.402 [0.384, 0.427] | 0.726 [0.710, 0.743] | 0.641 · 0.376 | 0.807 · 0.596 | 0.584 · 0.600 | 0.571 · 0.288 | 0.684 · 0.346 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.628 [0.614, 0.643] | 0.329 [0.318, 0.346] | 0.654 [0.638, 0.670] | 0.654 · 0.452 | 0.787 · 0.643 | 0.353 · 0.250 | 0.410 · 0.134 | 0.755 · 0.401 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.686 [0.671, 0.700] | 0.475 [0.452, 0.504] | 0.743 [0.725, 0.758] | 0.744 · 0.540 | 0.779 · 0.611 | 0.496 · 0.329 | 0.555 · 0.197 | 0.765 · 0.426 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.693 [0.678, 0.707] | 0.474 [0.451, 0.506] | 0.762 [0.748, 0.774] | 0.749 · 0.543 | 0.783 · 0.542 | 0.500 · 0.528 | 0.567 · 0.277 | 0.765 · 0.420 |
| **six-head small ResNet, SGD, UPGrad** | 0.698 [0.680, 0.716] | 0.458 [0.432, 0.493] | 0.750 [0.738, 0.762] | 0.740 · 0.534 | 0.767 · 0.593 | 0.566 · 0.468 | 0.647 · 0.199 | 0.751 · 0.408 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.601 · 0.514 | 0.199 · 0.004 | 0.546 · 0.515 | 0.487 · 0.136 |
| **six-head small ResNet, SGD, MGDA** | 0.572 · 0.536 | 0.500 · 0.004 | 0.461 · 0.528 | 0.496 · 0.118 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.573 · 0.527 | 0.404 · 0.014 | 0.514 · 0.547 | 0.541 · 0.130 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.598 · 0.456 | 0.444 · 0.005 | 0.461 · 0.510 | 0.494 · 0.122 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.608 · 0.510 | 0.825 · 0.050 | 0.545 · 0.559 | 0.539 · 0.161 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.604 · 0.507 | 0.492 · 0.005 | 0.468 · 0.532 | 0.496 · 0.111 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.621 · 0.475 | 0.494 · 0.005 | 0.481 · 0.522 | 0.496 · 0.102 |
| **six-head small ResNet, SGD, UPGrad** | 0.507 · 0.435 | 0.472 · 0.008 | 0.518 · 0.540 | 0.496 · 0.107 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.519 [0.515, 0.523] | 0.652 [0.641, 0.667] | 0.520 [0.513, 0.527] | 0.500 · 0.815 | 0.543 · 0.759 | 0.500 · 0.646 | 0.500 · 0.600 | 0.500 · 0.583 |
| **six-head small ResNet, SGD, MGDA** | 0.669 [0.655, 0.684] | 0.816 [0.805, 0.828] | 0.732 [0.719, 0.745] | 0.608 · 0.845 | 0.682 · 0.852 | 0.675 · 0.896 | 0.683 · 0.781 | 0.671 · 0.819 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.666 [0.652, 0.680] | 0.822 [0.815, 0.829] | 0.720 [0.709, 0.729] | 0.621 · 0.792 | 0.689 · 0.860 | 0.661 · 0.816 | 0.640 · 0.778 | 0.689 · 0.867 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.682 [0.664, 0.700] | 0.830 [0.817, 0.842] | 0.738 [0.722, 0.752] | 0.652 · 0.839 | 0.692 · 0.870 | 0.759 · 0.906 | 0.615 · 0.735 | 0.696 · 0.823 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.647 [0.628, 0.665] | 0.817 [0.805, 0.830] | 0.706 [0.690, 0.720] | 0.636 · 0.861 | 0.680 · 0.858 | 0.663 · 0.837 | 0.648 · 0.772 | 0.639 · 0.836 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.658 [0.645, 0.671] | 0.821 [0.813, 0.830] | 0.726 [0.716, 0.736] | 0.598 · 0.778 | 0.684 · 0.865 | 0.725 · 0.902 | 0.648 · 0.763 | 0.687 · 0.882 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.650 [0.638, 0.662] | 0.820 [0.813, 0.829] | 0.735 [0.724, 0.745] | 0.533 · 0.783 | 0.627 · 0.859 | 0.736 · 0.873 | 0.598 · 0.750 | 0.719 · 0.872 |
| **six-head small ResNet, SGD, UPGrad** | 0.689 [0.676, 0.701] | 0.853 [0.844, 0.862] | 0.747 [0.735, 0.759] | 0.670 · 0.857 | 0.677 · 0.858 | 0.708 · 0.913 | 0.669 · 0.798 | 0.733 · 0.876 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.513 · 0.529 | 0.557 · 0.977 | 0.507 · 0.345 | 0.517 · 0.719 |
| **six-head small ResNet, SGD, MGDA** | 0.499 · 0.527 | 0.481 · 0.964 | 0.539 · 0.462 | 0.466 · 0.668 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.516 · 0.576 | 0.488 · 0.947 | 0.508 · 0.363 | 0.470 · 0.686 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.479 · 0.529 | 0.625 · 0.955 | 0.539 · 0.406 | 0.540 · 0.723 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.479 · 0.508 | 0.500 · 0.948 | 0.499 · 0.401 | 0.497 · 0.752 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.477 · 0.507 | 0.557 · 0.950 | 0.511 · 0.415 | 0.498 · 0.674 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.457 · 0.536 | 0.498 · 0.928 | 0.590 · 0.453 | 0.524 · 0.670 |
| **six-head small ResNet, SGD, UPGrad** | 0.486 · 0.525 | 0.481 · 0.972 | 0.520 · 0.445 | 0.543 · 0.714 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.511 [0.511, 0.511] | 0.524 [0.515, 0.540] | 0.498 [0.491, 0.505] | 0.500 · 0.738 | 0.500 · 0.513 | 0.500 · 0.541 | 0.500 · 0.508 | 0.500 · 0.502 |
| **six-head small ResNet, SGD, MGDA** | 0.584 [0.566, 0.601] | 0.625 [0.608, 0.648] | 0.636 [0.618, 0.652] | 0.572 · 0.689 | 0.587 · 0.633 | 0.542 · 0.742 | 0.575 · 0.538 | 0.609 · 0.624 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.566 [0.549, 0.582] | 0.620 [0.607, 0.637] | 0.597 [0.582, 0.610] | 0.587 · 0.701 | 0.589 · 0.616 | 0.500 · 0.545 | 0.475 · 0.544 | 0.634 · 0.621 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.591 [0.570, 0.612] | 0.632 [0.608, 0.662] | 0.632 [0.611, 0.652] | 0.576 · 0.686 | 0.573 · 0.662 | 0.668 · 0.770 | 0.524 · 0.481 | 0.618 · 0.611 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.551 [0.529, 0.572] | 0.635 [0.613, 0.659] | 0.598 [0.580, 0.616] | 0.574 · 0.757 | 0.597 · 0.681 | 0.560 · 0.750 | 0.495 · 0.522 | 0.569 · 0.600 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.599 [0.584, 0.614] | 0.622 [0.602, 0.647] | 0.634 [0.619, 0.648] | 0.576 · 0.710 | 0.578 · 0.602 | 0.704 · 0.824 | 0.550 · 0.524 | 0.640 · 0.653 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.588 [0.572, 0.603] | 0.615 [0.598, 0.639] | 0.625 [0.611, 0.641] | 0.466 · 0.642 | 0.582 · 0.633 | 0.718 · 0.808 | 0.505 · 0.550 | 0.623 · 0.584 |
| **six-head small ResNet, SGD, UPGrad** | 0.595 [0.579, 0.610] | 0.644 [0.623, 0.669] | 0.628 [0.611, 0.643] | 0.584 · 0.695 | 0.571 · 0.590 | 0.687 · 0.797 | 0.516 · 0.550 | 0.633 · 0.641 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.513 · 0.529 | 0.507 · 0.345 | 0.517 · 0.719 |
| **six-head small ResNet, SGD, MGDA** | 0.499 · 0.527 | 0.539 · 0.462 | 0.466 · 0.668 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.516 · 0.576 | 0.508 · 0.363 | 0.470 · 0.686 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.479 · 0.529 | 0.539 · 0.406 | 0.540 · 0.723 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.479 · 0.508 | 0.499 · 0.401 | 0.497 · 0.752 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.477 · 0.507 | 0.511 · 0.415 | 0.498 · 0.674 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.457 · 0.536 | 0.590 · 0.453 | 0.524 · 0.670 |
| **six-head small ResNet, SGD, UPGrad** | 0.486 · 0.525 | 0.520 · 0.445 | 0.543 · 0.714 |
