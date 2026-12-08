# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_lr0.003`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, UPGrad: seed 0 on folds 1, 4, 5; seeds 0–4 on folds 2, 3

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.865 [0.850, 0.879] | 0.942 [0.930, 0.952] | 0.976 [0.972, 0.979] | 0.510 · 0.600 | 0.970 · 0.993 | 0.995 · 1.000 | 0.955 · 0.984 | 0.895 · 0.985 |
| **six-head CNN, AdamW, MGDA** | 0.805 [0.787, 0.822] | 0.843 [0.828, 0.860] | 0.928 [0.921, 0.935] | 0.615 · 0.624 | 0.930 · 0.947 | 0.930 · 0.986 | 0.875 · 0.959 | 0.675 · 0.788 |
| **six-head CNN, AdamW, MGDA-GN** | 0.791 [0.775, 0.807] | 0.895 [0.877, 0.912] | 0.949 [0.940, 0.957] | 0.430 · 0.631 | 0.955 · 0.997 | 0.950 · 0.957 | 0.910 · 0.963 | 0.710 · 0.935 |
| **six-head CNN, AdamW, MGDA-LN** | 0.804 [0.787, 0.822] | 0.905 [0.889, 0.921] | 0.956 [0.948, 0.964] | 0.585 · 0.735 | 0.930 · 0.962 | 0.955 · 0.992 | 0.875 · 0.957 | 0.675 · 0.906 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.876 [0.859, 0.892] | 0.890 [0.874, 0.908] | 0.953 [0.945, 0.961] | 0.680 · 0.699 | 0.920 · 0.978 | 0.970 · 0.995 | 0.900 · 0.944 | 0.910 · 0.961 |
| **six-head CNN, AdamW, SVD-PGA** | 0.781 [0.765, 0.798] | 0.852 [0.840, 0.865] | 0.926 [0.919, 0.933] | 0.585 · 0.596 | 0.855 · 0.936 | 0.990 · 0.997 | 0.715 · 0.905 | 0.760 · 0.931 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.747 [0.729, 0.764] | 0.872 [0.858, 0.887] | 0.927 [0.918, 0.936] | 0.550 · 0.501 | 0.945 · 0.992 | 0.885 · 0.975 | 0.825 · 0.932 | 0.530 · 0.871 |
| **six-head CNN, AdamW, UPGrad** | 0.878 [0.868, 0.889] | 0.927 [0.919, 0.935] | 0.963 [0.958, 0.967] | 0.530 · 0.626 | 0.980 · 0.996 | 1.000 · 1.000 | 0.910 · 0.988 | 0.970 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.616 [0.599, 0.634] | 0.462 [0.443, 0.487] | 0.650 [0.633, 0.667] | 0.577 · 0.544 | 0.701 · 0.609 | 0.564 · 0.488 | 0.529 · 0.209 | 0.695 · 0.415 |
| **six-head CNN, AdamW, MGDA** | 0.544 [0.530, 0.558] | 0.451 [0.431, 0.474] | 0.598 [0.582, 0.615] | 0.551 · 0.549 | 0.693 · 0.647 | 0.500 · 0.275 | 0.533 · 0.212 | 0.503 · 0.350 |
| **six-head CNN, AdamW, MGDA-GN** | 0.596 [0.580, 0.611] | 0.433 [0.415, 0.458] | 0.613 [0.597, 0.628] | 0.669 · 0.581 | 0.701 · 0.595 | 0.495 · 0.482 | 0.529 · 0.208 | 0.619 · 0.384 |
| **six-head CNN, AdamW, MGDA-LN** | 0.639 [0.621, 0.657] | 0.472 [0.452, 0.498] | 0.671 [0.658, 0.684] | 0.676 · 0.578 | 0.693 · 0.624 | 0.543 · 0.570 | 0.506 · 0.238 | 0.690 · 0.451 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.577 [0.561, 0.594] | 0.398 [0.384, 0.422] | 0.595 [0.576, 0.613] | 0.608 · 0.513 | 0.686 · 0.643 | 0.500 · 0.512 | 0.491 · 0.243 | 0.607 · 0.400 |
| **six-head CNN, AdamW, SVD-PGA** | 0.614 [0.602, 0.625] | 0.465 [0.441, 0.496] | 0.662 [0.646, 0.676] | 0.663 · 0.575 | 0.701 · 0.625 | 0.484 · 0.467 | 0.540 · 0.273 | 0.708 · 0.416 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.666 [0.649, 0.683] | 0.525 [0.497, 0.563] | 0.709 [0.690, 0.727] | 0.683 · 0.592 | 0.692 · 0.612 | 0.642 · 0.554 | 0.523 · 0.203 | 0.675 · 0.402 |
| **six-head CNN, AdamW, UPGrad** | 0.621 [0.609, 0.633] | 0.484 [0.459, 0.513] | 0.652 [0.638, 0.665] | 0.654 · 0.590 | 0.701 · 0.621 | 0.495 · 0.479 | 0.545 · 0.237 | 0.708 · 0.414 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.497 · 0.467 | 0.437 · 0.516 | 0.504 · 0.114 |
| **six-head CNN, AdamW, MGDA** | 0.497 · 0.483 | 0.423 · 0.557 | 0.406 · 0.090 |
| **six-head CNN, AdamW, MGDA-GN** | 0.497 · 0.363 | 0.427 · 0.523 | 0.505 · 0.145 |
| **six-head CNN, AdamW, MGDA-LN** | 0.590 · 0.525 | 0.433 · 0.506 | 0.491 · 0.128 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.499 · 0.389 | 0.431 · 0.425 | 0.488 · 0.087 |
| **six-head CNN, AdamW, SVD-PGA** | 0.499 · 0.467 | 0.454 · 0.498 | 0.504 · 0.174 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.512 · 0.559 | 0.586 · 0.561 | 0.542 · 0.187 |
| **six-head CNN, AdamW, UPGrad** | 0.534 · 0.441 | 0.447 · 0.548 | 0.501 · 0.126 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.676 [0.658, 0.693] | 0.430 [0.410, 0.455] | 0.721 [0.706, 0.736] | 0.592 · 0.502 | 0.791 · 0.606 | 0.618 · 0.485 | 0.625 · 0.208 | 0.733 · 0.375 |
| **six-head CNN, AdamW, MGDA** | 0.605 [0.591, 0.617] | 0.421 [0.399, 0.445] | 0.666 [0.651, 0.679] | 0.661 · 0.536 | 0.776 · 0.632 | 0.500 · 0.196 | 0.627 · 0.205 | 0.514 · 0.331 |
| **six-head CNN, AdamW, MGDA-GN** | 0.627 [0.613, 0.641] | 0.381 [0.364, 0.406] | 0.650 [0.636, 0.665] | 0.696 · 0.562 | 0.791 · 0.591 | 0.496 · 0.421 | 0.485 · 0.158 | 0.709 · 0.381 |
| **six-head CNN, AdamW, MGDA-LN** | 0.704 [0.688, 0.721] | 0.457 [0.436, 0.483] | 0.745 [0.732, 0.757] | 0.764 · 0.565 | 0.783 · 0.618 | 0.570 · 0.529 | 0.556 · 0.230 | 0.772 · 0.446 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.655 [0.640, 0.669] | 0.380 [0.365, 0.403] | 0.683 [0.665, 0.701] | 0.697 · 0.491 | 0.775 · 0.633 | 0.500 · 0.464 | 0.576 · 0.242 | 0.726 · 0.399 |
| **six-head CNN, AdamW, SVD-PGA** | 0.688 [0.678, 0.697] | 0.452 [0.427, 0.483] | 0.746 [0.734, 0.758] | 0.758 · 0.571 | 0.791 · 0.611 | 0.489 · 0.463 | 0.627 · 0.265 | 0.795 · 0.413 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.725 [0.710, 0.740] | 0.512 [0.484, 0.548] | 0.778 [0.762, 0.794] | 0.767 · 0.575 | 0.767 · 0.600 | 0.666 · 0.548 | 0.568 · 0.192 | 0.754 · 0.401 |
| **six-head CNN, AdamW, UPGrad** | 0.663 [0.653, 0.674] | 0.374 [0.361, 0.394] | 0.695 [0.684, 0.707] | 0.759 · 0.585 | 0.791 · 0.612 | 0.496 · 0.476 | 0.620 · 0.235 | 0.657 · 0.226 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.497 · 0.467 | 0.402 · 0.006 | 0.437 · 0.516 | 0.504 · 0.114 |
| **six-head CNN, AdamW, MGDA** | 0.497 · 0.483 | 0.394 · 0.010 | 0.423 · 0.557 | 0.406 · 0.090 |
| **six-head CNN, AdamW, MGDA-GN** | 0.497 · 0.363 | 0.363 · 0.005 | 0.427 · 0.523 | 0.505 · 0.145 |
| **six-head CNN, AdamW, MGDA-LN** | 0.590 · 0.525 | 0.496 · 0.005 | 0.433 · 0.506 | 0.491 · 0.128 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.499 · 0.389 | 0.478 · 0.007 | 0.431 · 0.425 | 0.488 · 0.087 |
| **six-head CNN, AdamW, SVD-PGA** | 0.499 · 0.467 | 0.496 · 0.004 | 0.454 · 0.498 | 0.504 · 0.174 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.512 · 0.559 | 0.484 · 0.004 | 0.586 · 0.561 | 0.542 · 0.187 |
| **six-head CNN, AdamW, UPGrad** | 0.534 · 0.441 | 0.412 · 0.004 | 0.447 · 0.548 | 0.501 · 0.126 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.674 [0.659, 0.688] | 0.836 [0.828, 0.844] | 0.743 [0.732, 0.754] | 0.606 · 0.848 | 0.683 · 0.866 | 0.766 · 0.896 | 0.654 · 0.779 | 0.698 · 0.868 |
| **six-head CNN, AdamW, MGDA** | 0.675 [0.661, 0.688] | 0.840 [0.832, 0.849] | 0.747 [0.736, 0.758] | 0.645 · 0.870 | 0.685 · 0.833 | 0.727 · 0.912 | 0.667 · 0.776 | 0.694 · 0.869 |
| **six-head CNN, AdamW, MGDA-GN** | 0.684 [0.667, 0.701] | 0.829 [0.819, 0.840] | 0.732 [0.719, 0.744] | 0.624 · 0.864 | 0.688 · 0.861 | 0.758 · 0.886 | 0.650 · 0.782 | 0.702 · 0.862 |
| **six-head CNN, AdamW, MGDA-LN** | 0.705 [0.695, 0.715] | 0.846 [0.840, 0.854] | 0.762 [0.752, 0.771] | 0.704 · 0.873 | 0.681 · 0.863 | 0.710 · 0.919 | 0.667 · 0.769 | 0.758 · 0.872 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.696 [0.680, 0.711] | 0.851 [0.842, 0.860] | 0.760 [0.746, 0.774] | 0.630 · 0.861 | 0.671 · 0.866 | 0.777 · 0.919 | 0.688 · 0.795 | 0.717 · 0.866 |
| **six-head CNN, AdamW, SVD-PGA** | 0.677 [0.663, 0.690] | 0.840 [0.830, 0.850] | 0.743 [0.729, 0.757] | 0.616 · 0.830 | 0.687 · 0.858 | 0.660 · 0.899 | 0.690 · 0.818 | 0.725 · 0.852 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.680 [0.662, 0.698] | 0.826 [0.814, 0.837] | 0.732 [0.717, 0.747] | 0.614 · 0.810 | 0.652 · 0.840 | 0.788 · 0.915 | 0.652 · 0.775 | 0.670 · 0.839 |
| **six-head CNN, AdamW, UPGrad** | 0.685 [0.670, 0.699] | 0.834 [0.827, 0.844] | 0.746 [0.736, 0.756] | 0.623 · 0.800 | 0.684 · 0.864 | 0.751 · 0.911 | 0.662 · 0.773 | 0.687 · 0.880 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.480 · 0.523 | 0.543 · 0.939 | 0.529 · 0.421 | 0.474 · 0.711 |
| **six-head CNN, AdamW, MGDA** | 0.472 · 0.529 | 0.485 · 0.959 | 0.517 · 0.406 | 0.469 · 0.709 |
| **six-head CNN, AdamW, MGDA-GN** | 0.487 · 0.592 | 0.498 · 0.946 | 0.513 · 0.331 | 0.498 · 0.662 |
| **six-head CNN, AdamW, MGDA-LN** | 0.542 · 0.642 | 0.496 · 0.949 | 0.523 · 0.437 | 0.474 · 0.684 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.481 · 0.536 | 0.498 · 0.955 | 0.526 · 0.426 | 0.541 · 0.728 |
| **six-head CNN, AdamW, SVD-PGA** | 0.505 · 0.537 | 0.541 · 0.962 | 0.525 · 0.416 | 0.458 · 0.679 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.527 · 0.559 | 0.545 · 0.956 | 0.515 · 0.346 | 0.523 · 0.693 |
| **six-head CNN, AdamW, UPGrad** | 0.509 · 0.579 | 0.500 · 0.944 | 0.515 · 0.378 | 0.489 · 0.653 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.579 [0.563, 0.597] | 0.637 [0.615, 0.662] | 0.623 [0.608, 0.639] | 0.499 · 0.687 | 0.579 · 0.669 | 0.689 · 0.733 | 0.549 · 0.533 | 0.641 · 0.603 |
| **six-head CNN, AdamW, MGDA** | 0.577 [0.561, 0.595] | 0.644 [0.625, 0.667] | 0.642 [0.627, 0.657] | 0.547 · 0.729 | 0.583 · 0.626 | 0.626 · 0.810 | 0.562 · 0.580 | 0.634 · 0.609 |
| **six-head CNN, AdamW, MGDA-GN** | 0.580 [0.559, 0.601] | 0.617 [0.598, 0.642] | 0.610 [0.591, 0.628] | 0.542 · 0.716 | 0.584 · 0.615 | 0.652 · 0.738 | 0.512 · 0.570 | 0.615 · 0.602 |
| **six-head CNN, AdamW, MGDA-LN** | 0.606 [0.592, 0.620] | 0.652 [0.634, 0.675] | 0.654 [0.640, 0.668] | 0.646 · 0.730 | 0.577 · 0.656 | 0.578 · 0.803 | 0.562 · 0.524 | 0.656 · 0.576 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.608 [0.590, 0.627] | 0.643 [0.616, 0.676] | 0.646 [0.626, 0.667] | 0.552 · 0.666 | 0.569 · 0.654 | 0.703 · 0.812 | 0.589 · 0.570 | 0.636 · 0.612 |
| **six-head CNN, AdamW, SVD-PGA** | 0.554 [0.538, 0.571] | 0.622 [0.599, 0.651] | 0.628 [0.609, 0.648] | 0.533 · 0.715 | 0.578 · 0.665 | 0.497 · 0.723 | 0.521 · 0.583 | 0.636 · 0.545 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.613 [0.592, 0.635] | 0.622 [0.601, 0.647] | 0.629 [0.609, 0.649] | 0.571 · 0.693 | 0.582 · 0.620 | 0.722 · 0.823 | 0.562 · 0.568 | 0.598 · 0.558 |
| **six-head CNN, AdamW, UPGrad** | 0.600 [0.582, 0.618] | 0.624 [0.605, 0.648] | 0.631 [0.616, 0.646] | 0.580 · 0.697 | 0.578 · 0.653 | 0.644 · 0.783 | 0.555 · 0.549 | 0.618 · 0.628 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.480 · 0.523 | 0.529 · 0.421 | 0.474 · 0.711 |
| **six-head CNN, AdamW, MGDA** | 0.472 · 0.529 | 0.517 · 0.406 | 0.469 · 0.709 |
| **six-head CNN, AdamW, MGDA-GN** | 0.487 · 0.592 | 0.513 · 0.331 | 0.498 · 0.662 |
| **six-head CNN, AdamW, MGDA-LN** | 0.542 · 0.642 | 0.523 · 0.437 | 0.474 · 0.684 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.481 · 0.536 | 0.526 · 0.426 | 0.541 · 0.728 |
| **six-head CNN, AdamW, SVD-PGA** | 0.505 · 0.537 | 0.525 · 0.416 | 0.458 · 0.679 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.527 · 0.559 | 0.515 · 0.346 | 0.523 · 0.693 |
| **six-head CNN, AdamW, UPGrad** | 0.509 · 0.579 | 0.515 · 0.378 | 0.489 · 0.653 |
