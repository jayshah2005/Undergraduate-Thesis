# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_dropout0.25_lr0.1_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, UPGrad: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.703 [0.686, 0.719] | 0.705 [0.693, 0.719] | 0.862 [0.855, 0.868] | 0.695 · 0.753 | 0.495 · 0.535 | 0.695 · 0.706 | 0.815 · 0.849 | 0.815 · 0.920 |
| **six-head CNN, SGD, MGDA** | 0.783 [0.766, 0.801] | 0.816 [0.800, 0.835] | 0.917 [0.908, 0.926] | 0.680 · 0.719 | 0.835 · 0.908 | 0.810 · 0.983 | 0.830 · 0.901 | 0.760 · 0.850 |
| **six-head CNN, SGD, MGDA-GN** | 0.831 [0.813, 0.849] | 0.888 [0.873, 0.902] | 0.945 [0.938, 0.951] | 0.650 · 0.634 | 0.850 · 0.956 | 0.945 · 0.983 | 0.885 · 0.953 | 0.825 · 0.950 |
| **six-head CNN, SGD, MGDA-LN** | 0.740 [0.719, 0.763] | 0.821 [0.804, 0.839] | 0.918 [0.908, 0.927] | 0.570 · 0.674 | 0.760 · 0.864 | 0.800 · 0.928 | 0.815 · 0.868 | 0.755 · 0.952 |
| **six-head CNN, SGD, MGDA-LGN** | 0.786 [0.767, 0.804] | 0.873 [0.858, 0.889] | 0.929 [0.920, 0.938] | 0.535 · 0.606 | 0.885 · 0.951 | 0.945 · 0.993 | 0.865 · 0.943 | 0.700 · 0.884 |
| **six-head CNN, SGD, SVD-PGA** | 0.786 [0.768, 0.804] | 0.847 [0.831, 0.863] | 0.924 [0.916, 0.932] | 0.625 · 0.660 | 0.830 · 0.847 | 0.910 · 0.989 | 0.845 · 0.906 | 0.720 · 0.828 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.813 [0.796, 0.830] | 0.884 [0.870, 0.898] | 0.933 [0.927, 0.939] | 0.640 · 0.668 | 0.865 · 0.943 | 0.975 · 0.999 | 0.685 · 0.895 | 0.900 · 0.996 |
| **six-head CNN, SGD, UPGrad** | 0.816 [0.797, 0.835] | 0.844 [0.828, 0.862] | 0.936 [0.927, 0.944] | 0.650 · 0.676 | 0.835 · 0.920 | 0.935 · 0.996 | 0.845 · 0.936 | 0.815 · 0.891 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.566 [0.552, 0.580] | 0.391 [0.374, 0.419] | 0.584 [0.569, 0.598] | 0.500 · 0.386 | 0.498 · 0.401 | 0.500 · 0.603 | 0.555 · 0.331 | 0.579 · 0.407 |
| **six-head CNN, SGD, MGDA** | 0.603 [0.582, 0.622] | 0.396 [0.383, 0.419] | 0.610 [0.594, 0.627] | 0.658 · 0.514 | 0.672 · 0.635 | 0.500 · 0.448 | 0.547 · 0.217 | 0.674 · 0.421 |
| **six-head CNN, SGD, MGDA-GN** | 0.616 [0.595, 0.635] | 0.454 [0.439, 0.478] | 0.612 [0.598, 0.625] | 0.587 · 0.510 | 0.652 · 0.608 | 0.500 · 0.442 | 0.562 · 0.267 | 0.648 · 0.401 |
| **six-head CNN, SGD, MGDA-LN** | 0.617 [0.597, 0.635] | 0.464 [0.445, 0.492] | 0.644 [0.629, 0.660] | 0.656 · 0.549 | 0.672 · 0.568 | 0.557 · 0.653 | 0.593 · 0.277 | 0.579 · 0.360 |
| **six-head CNN, SGD, MGDA-LGN** | 0.626 [0.608, 0.644] | 0.445 [0.429, 0.470] | 0.638 [0.623, 0.652] | 0.598 · 0.459 | 0.693 · 0.620 | 0.500 · 0.479 | 0.526 · 0.278 | 0.659 · 0.456 |
| **six-head CNN, SGD, SVD-PGA** | 0.595 [0.578, 0.613] | 0.489 [0.464, 0.518] | 0.639 [0.622, 0.655] | 0.576 · 0.539 | 0.691 · 0.646 | 0.500 · 0.405 | 0.555 · 0.236 | 0.636 · 0.378 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.559 [0.541, 0.577] | 0.466 [0.447, 0.488] | 0.621 [0.605, 0.636] | 0.556 · 0.526 | 0.688 · 0.631 | 0.517 · 0.493 | 0.574 · 0.279 | 0.537 · 0.403 |
| **six-head CNN, SGD, UPGrad** | 0.598 [0.576, 0.620] | 0.476 [0.450, 0.510] | 0.645 [0.625, 0.665] | 0.631 · 0.544 | 0.662 · 0.608 | 0.530 · 0.469 | 0.566 · 0.268 | 0.607 · 0.386 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.570 · 0.487 | 0.551 · 0.487 | 0.498 · 0.113 |
| **six-head CNN, SGD, MGDA** | 0.497 · 0.374 | 0.463 · 0.468 | 0.500 · 0.165 |
| **six-head CNN, SGD, MGDA-GN** | 0.600 · 0.520 | 0.517 · 0.493 | 0.514 · 0.108 |
| **six-head CNN, SGD, MGDA-LN** | 0.536 · 0.499 | 0.462 · 0.489 | 0.529 · 0.130 |
| **six-head CNN, SGD, MGDA-LGN** | 0.577 · 0.477 | 0.508 · 0.485 | 0.492 · 0.099 |
| **six-head CNN, SGD, SVD-PGA** | 0.511 · 0.463 | 0.477 · 0.556 | 0.528 · 0.134 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.430 · 0.426 | 0.467 · 0.546 | 0.468 · 0.123 |
| **six-head CNN, SGD, UPGrad** | 0.508 · 0.522 | 0.489 · 0.514 | 0.497 · 0.110 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.582 [0.570, 0.594] | 0.305 [0.292, 0.330] | 0.591 [0.578, 0.604] | 0.500 · 0.263 | 0.496 · 0.292 | 0.500 · 0.295 | 0.576 · 0.325 | 0.668 · 0.394 |
| **six-head CNN, SGD, MGDA** | 0.664 [0.646, 0.682] | 0.387 [0.373, 0.411] | 0.717 [0.703, 0.730] | 0.734 · 0.507 | 0.755 · 0.634 | 0.500 · 0.443 | 0.624 · 0.207 | 0.742 · 0.421 |
| **six-head CNN, SGD, MGDA-GN** | 0.672 [0.654, 0.689] | 0.434 [0.418, 0.460] | 0.692 [0.681, 0.703] | 0.708 · 0.496 | 0.731 · 0.599 | 0.500 · 0.425 | 0.575 · 0.264 | 0.746 · 0.401 |
| **six-head CNN, SGD, MGDA-LN** | 0.649 [0.629, 0.668] | 0.416 [0.396, 0.445] | 0.681 [0.666, 0.696] | 0.716 · 0.530 | 0.742 · 0.558 | 0.558 · 0.610 | 0.639 · 0.232 | 0.574 · 0.246 |
| **six-head CNN, SGD, MGDA-LGN** | 0.648 [0.631, 0.665] | 0.394 [0.376, 0.419] | 0.684 [0.670, 0.697] | 0.601 · 0.376 | 0.728 · 0.582 | 0.500 · 0.467 | 0.539 · 0.270 | 0.736 · 0.451 |
| **six-head CNN, SGD, SVD-PGA** | 0.631 [0.613, 0.647] | 0.397 [0.374, 0.432] | 0.668 [0.651, 0.684] | 0.718 · 0.528 | 0.764 · 0.633 | 0.500 · 0.402 | 0.586 · 0.157 | 0.589 · 0.217 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.573 [0.556, 0.589] | 0.407 [0.387, 0.430] | 0.651 [0.636, 0.667] | 0.595 · 0.500 | 0.645 · 0.573 | 0.526 · 0.486 | 0.657 · 0.264 | 0.503 · 0.353 |
| **six-head CNN, SGD, UPGrad** | 0.673 [0.653, 0.693] | 0.463 [0.436, 0.497] | 0.739 [0.724, 0.754] | 0.730 · 0.530 | 0.743 · 0.599 | 0.540 · 0.466 | 0.635 · 0.256 | 0.722 · 0.386 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.570 · 0.487 | 0.277 · 0.006 | 0.551 · 0.487 | 0.498 · 0.113 |
| **six-head CNN, SGD, MGDA** | 0.497 · 0.374 | 0.498 · 0.004 | 0.463 · 0.468 | 0.500 · 0.165 |
| **six-head CNN, SGD, MGDA-GN** | 0.600 · 0.520 | 0.492 · 0.005 | 0.517 · 0.493 | 0.514 · 0.108 |
| **six-head CNN, SGD, MGDA-LN** | 0.536 · 0.499 | 0.400 · 0.005 | 0.462 · 0.489 | 0.529 · 0.130 |
| **six-head CNN, SGD, MGDA-LGN** | 0.577 · 0.477 | 0.410 · 0.004 | 0.508 · 0.485 | 0.492 · 0.099 |
| **six-head CNN, SGD, SVD-PGA** | 0.511 · 0.463 | 0.371 · 0.004 | 0.477 · 0.556 | 0.528 · 0.134 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.430 · 0.426 | 0.337 · 0.004 | 0.467 · 0.546 | 0.468 · 0.123 |
| **six-head CNN, SGD, UPGrad** | 0.508 · 0.522 | 0.490 · 0.004 | 0.489 · 0.514 | 0.497 · 0.110 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.528 [0.516, 0.541] | 0.733 [0.722, 0.745] | 0.631 [0.616, 0.644] | 0.616 · 0.845 | 0.500 · 0.666 | 0.500 · 0.894 | 0.602 · 0.775 | 0.499 · 0.774 |
| **six-head CNN, SGD, MGDA** | 0.662 [0.647, 0.677] | 0.819 [0.806, 0.832] | 0.716 [0.702, 0.731] | 0.597 · 0.862 | 0.694 · 0.841 | 0.776 · 0.910 | 0.656 · 0.759 | 0.651 · 0.800 |
| **six-head CNN, SGD, MGDA-GN** | 0.670 [0.651, 0.688] | 0.829 [0.818, 0.841] | 0.727 [0.712, 0.740] | 0.657 · 0.854 | 0.646 · 0.852 | 0.763 · 0.898 | 0.660 · 0.764 | 0.662 · 0.817 |
| **six-head CNN, SGD, MGDA-LN** | 0.668 [0.652, 0.684] | 0.830 [0.817, 0.842] | 0.744 [0.729, 0.757] | 0.621 · 0.859 | 0.695 · 0.868 | 0.797 · 0.926 | 0.573 · 0.766 | 0.688 · 0.855 |
| **six-head CNN, SGD, MGDA-LGN** | 0.661 [0.647, 0.675] | 0.820 [0.810, 0.830] | 0.726 [0.713, 0.739] | 0.653 · 0.829 | 0.691 · 0.860 | 0.731 · 0.914 | 0.594 · 0.758 | 0.695 · 0.856 |
| **six-head CNN, SGD, SVD-PGA** | 0.677 [0.661, 0.693] | 0.834 [0.825, 0.843] | 0.740 [0.727, 0.752] | 0.623 · 0.861 | 0.665 · 0.831 | 0.693 · 0.906 | 0.698 · 0.774 | 0.700 · 0.860 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.676 [0.661, 0.692] | 0.820 [0.809, 0.832] | 0.738 [0.725, 0.750] | 0.620 · 0.816 | 0.659 · 0.856 | 0.714 · 0.906 | 0.665 · 0.767 | 0.665 · 0.816 |
| **six-head CNN, SGD, UPGrad** | 0.641 [0.624, 0.657] | 0.821 [0.810, 0.831] | 0.709 [0.697, 0.722] | 0.633 · 0.843 | 0.687 · 0.850 | 0.736 · 0.914 | 0.673 · 0.782 | 0.567 · 0.846 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.466 · 0.551 | 0.459 · 0.965 | 0.433 · 0.329 | 0.484 · 0.668 |
| **six-head CNN, SGD, MGDA** | 0.474 · 0.510 | 0.531 · 0.978 | 0.538 · 0.394 | 0.527 · 0.680 |
| **six-head CNN, SGD, MGDA-GN** | 0.486 · 0.544 | 0.531 · 0.964 | 0.497 · 0.383 | 0.550 · 0.679 |
| **six-head CNN, SGD, MGDA-LN** | 0.490 · 0.555 | 0.479 · 0.950 | 0.581 · 0.528 | 0.545 · 0.715 |
| **six-head CNN, SGD, MGDA-LGN** | 0.449 · 0.505 | 0.590 · 0.948 | 0.542 · 0.452 | 0.464 · 0.657 |
| **six-head CNN, SGD, SVD-PGA** | 0.483 · 0.514 | 0.541 · 0.971 | 0.551 · 0.461 | 0.488 · 0.682 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.512 · 0.530 | 0.570 · 0.953 | 0.519 · 0.441 | 0.524 · 0.705 |
| **six-head CNN, SGD, UPGrad** | 0.483 · 0.502 | 0.533 · 0.965 | 0.483 · 0.353 | 0.496 · 0.680 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.475 [0.463, 0.488] | 0.532 [0.519, 0.551] | 0.546 [0.529, 0.562] | 0.545 · 0.719 | 0.500 · 0.466 | 0.500 · 0.790 | 0.487 · 0.581 | 0.434 · 0.402 |
| **six-head CNN, SGD, MGDA** | 0.561 [0.544, 0.578] | 0.603 [0.585, 0.629] | 0.602 [0.582, 0.621] | 0.503 · 0.718 | 0.579 · 0.609 | 0.692 · 0.768 | 0.488 · 0.475 | 0.637 · 0.609 |
| **six-head CNN, SGD, MGDA-GN** | 0.557 [0.537, 0.578] | 0.601 [0.582, 0.627] | 0.605 [0.587, 0.624] | 0.556 · 0.711 | 0.479 · 0.568 | 0.700 · 0.721 | 0.501 · 0.510 | 0.605 · 0.646 |
| **six-head CNN, SGD, MGDA-LN** | 0.597 [0.578, 0.615] | 0.658 [0.636, 0.686] | 0.661 [0.644, 0.678] | 0.529 · 0.724 | 0.623 · 0.702 | 0.739 · 0.833 | 0.500 · 0.544 | 0.657 · 0.555 |
| **six-head CNN, SGD, MGDA-LGN** | 0.578 [0.562, 0.595] | 0.607 [0.589, 0.631] | 0.619 [0.603, 0.635] | 0.583 · 0.713 | 0.590 · 0.635 | 0.614 · 0.783 | 0.537 · 0.548 | 0.644 · 0.589 |
| **six-head CNN, SGD, SVD-PGA** | 0.580 [0.561, 0.600] | 0.632 [0.618, 0.652] | 0.634 [0.618, 0.651] | 0.557 · 0.716 | 0.577 · 0.629 | 0.556 · 0.755 | 0.580 · 0.540 | 0.628 · 0.591 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.581 [0.563, 0.599] | 0.638 [0.622, 0.659] | 0.641 [0.626, 0.656] | 0.589 · 0.710 | 0.546 · 0.636 | 0.578 · 0.765 | 0.494 · 0.514 | 0.622 · 0.635 |
| **six-head CNN, SGD, UPGrad** | 0.543 [0.524, 0.563] | 0.585 [0.566, 0.610] | 0.582 [0.566, 0.599] | 0.512 · 0.705 | 0.589 · 0.610 | 0.637 · 0.779 | 0.554 · 0.553 | 0.565 · 0.619 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.466 · 0.551 | 0.433 · 0.329 | 0.484 · 0.668 |
| **six-head CNN, SGD, MGDA** | 0.474 · 0.510 | 0.538 · 0.394 | 0.527 · 0.680 |
| **six-head CNN, SGD, MGDA-GN** | 0.486 · 0.544 | 0.497 · 0.383 | 0.550 · 0.679 |
| **six-head CNN, SGD, MGDA-LN** | 0.490 · 0.555 | 0.581 · 0.528 | 0.545 · 0.715 |
| **six-head CNN, SGD, MGDA-LGN** | 0.449 · 0.505 | 0.542 · 0.452 | 0.464 · 0.657 |
| **six-head CNN, SGD, SVD-PGA** | 0.483 · 0.514 | 0.551 · 0.461 | 0.488 · 0.682 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.512 · 0.530 | 0.519 · 0.441 | 0.524 · 0.705 |
| **six-head CNN, SGD, UPGrad** | 0.483 · 0.502 | 0.483 · 0.353 | 0.496 · 0.680 |
