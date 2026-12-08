# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.03_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.857 [0.839, 0.875] | 0.908 [0.895, 0.921] | 0.962 [0.957, 0.967] | 0.720 · 0.758 | 0.840 · 0.955 | 0.925 · 0.816 | 0.910 · 0.946 | 0.890 · 0.983 |
| **six-head small ResNet, SGD, MGDA** | 0.838 [0.819, 0.857] | 0.865 [0.849, 0.884] | 0.953 [0.945, 0.960] | 0.590 · 0.700 | 0.890 · 0.920 | 0.975 · 0.997 | 0.795 · 0.879 | 0.940 · 0.979 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.852 [0.840, 0.864] | 0.913 [0.903, 0.923] | 0.958 [0.953, 0.962] | 0.500 · 0.482 | 0.920 · 0.985 | 0.985 · 1.000 | 0.905 · 0.947 | 0.950 · 0.978 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.842 [0.825, 0.858] | 0.916 [0.905, 0.928] | 0.956 [0.949, 0.963] | 0.715 · 0.719 | 0.935 · 0.984 | 0.990 · 0.997 | 0.825 · 0.932 | 0.745 · 0.905 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.884 [0.868, 0.899] | 0.943 [0.931, 0.956] | 0.969 [0.962, 0.976] | 0.630 · 0.747 | 0.965 · 0.996 | 0.990 · 1.000 | 0.945 · 0.966 | 0.890 · 0.996 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.847 [0.831, 0.863] | 0.851 [0.838, 0.865] | 0.932 [0.925, 0.938] | 0.635 · 0.592 | 0.970 · 0.967 | 0.975 · 0.995 | 0.880 · 0.954 | 0.775 · 0.966 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.842 [0.825, 0.858] | 0.872 [0.858, 0.887] | 0.941 [0.933, 0.948] | 0.570 · 0.603 | 0.960 · 0.992 | 0.995 · 1.000 | 0.825 · 0.968 | 0.860 · 0.990 |
| **six-head small ResNet, SGD, UPGrad** | 0.900 [0.889, 0.910] | 0.967 [0.961, 0.972] | 0.985 [0.982, 0.988] | 0.605 · 0.683 | 0.990 · 0.987 | 0.995 · 1.000 | 0.975 · 0.993 | 0.935 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.584 [0.568, 0.599] | 0.460 [0.442, 0.491] | 0.632 [0.619, 0.645] | 0.524 · 0.553 | 0.658 · 0.521 | 0.500 · 0.380 | 0.535 · 0.204 | 0.700 · 0.402 |
| **six-head small ResNet, SGD, MGDA** | 0.645 [0.632, 0.656] | 0.521 [0.504, 0.542] | 0.685 [0.672, 0.697] | 0.669 · 0.589 | 0.701 · 0.648 | 0.500 · 0.395 | 0.497 · 0.234 | 0.686 · 0.523 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.612 [0.591, 0.635] | 0.472 [0.450, 0.506] | 0.665 [0.647, 0.683] | 0.590 · 0.580 | 0.682 · 0.670 | 0.566 · 0.502 | 0.515 · 0.234 | 0.625 · 0.392 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.630 [0.616, 0.644] | 0.461 [0.441, 0.489] | 0.649 [0.636, 0.663] | 0.663 · 0.536 | 0.701 · 0.614 | 0.550 · 0.459 | 0.554 · 0.252 | 0.685 · 0.471 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.558 [0.537, 0.580] | 0.457 [0.436, 0.489] | 0.643 [0.626, 0.659] | 0.473 · 0.458 | 0.701 · 0.624 | 0.503 · 0.492 | 0.539 · 0.202 | 0.623 · 0.388 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.620 [0.603, 0.638] | 0.484 [0.457, 0.517] | 0.672 [0.655, 0.689] | 0.655 · 0.559 | 0.709 · 0.622 | 0.533 · 0.497 | 0.542 · 0.246 | 0.691 · 0.424 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.587 [0.569, 0.604] | 0.450 [0.432, 0.475] | 0.637 [0.621, 0.652] | 0.643 · 0.542 | 0.709 · 0.667 | 0.528 · 0.517 | 0.569 · 0.234 | 0.509 · 0.361 |
| **six-head small ResNet, SGD, UPGrad** | 0.646 [0.631, 0.661] | 0.496 [0.474, 0.523] | 0.679 [0.665, 0.693] | 0.689 · 0.546 | 0.703 · 0.600 | 0.576 · 0.536 | 0.556 · 0.206 | 0.711 · 0.522 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.516 · 0.501 | 0.430 · 0.501 | 0.516 · 0.123 |
| **six-head small ResNet, SGD, MGDA** | 0.596 · 0.534 | 0.518 · 0.568 | 0.500 · 0.110 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.534 · 0.520 | 0.457 · 0.503 | 0.480 · 0.102 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.522 · 0.386 | 0.446 · 0.541 | 0.508 · 0.101 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.417 · 0.427 | 0.455 · 0.519 | 0.501 · 0.144 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.521 · 0.437 | 0.438 · 0.536 | 0.510 · 0.162 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.511 · 0.458 | 0.479 · 0.515 | 0.481 · 0.121 |
| **six-head small ResNet, SGD, UPGrad** | 0.512 · 0.442 | 0.489 · 0.552 | 0.498 · 0.092 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.613 [0.597, 0.629] | 0.335 [0.321, 0.354] | 0.649 [0.633, 0.665] | 0.594 · 0.528 | 0.666 · 0.367 | 0.496 · 0.344 | 0.534 · 0.128 | 0.781 · 0.402 |
| **six-head small ResNet, SGD, MGDA** | 0.670 [0.657, 0.683] | 0.418 [0.399, 0.445] | 0.720 [0.704, 0.735] | 0.751 · 0.578 | 0.743 · 0.455 | 0.500 · 0.391 | 0.474 · 0.158 | 0.740 · 0.438 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.647 [0.626, 0.667] | 0.432 [0.410, 0.467] | 0.719 [0.702, 0.735] | 0.658 · 0.569 | 0.768 · 0.659 | 0.608 · 0.498 | 0.562 · 0.228 | 0.568 · 0.304 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.679 [0.667, 0.691] | 0.436 [0.417, 0.465] | 0.724 [0.713, 0.735] | 0.601 · 0.388 | 0.791 · 0.606 | 0.589 · 0.453 | 0.642 · 0.251 | 0.760 · 0.471 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.574 [0.554, 0.595] | 0.325 [0.313, 0.344] | 0.653 [0.635, 0.671] | 0.517 · 0.418 | 0.776 · 0.610 | 0.445 · 0.294 | 0.520 · 0.119 | 0.663 · 0.388 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.693 [0.678, 0.710] | 0.473 [0.446, 0.506] | 0.760 [0.747, 0.773] | 0.740 · 0.545 | 0.795 · 0.621 | 0.554 · 0.493 | 0.633 · 0.236 | 0.768 · 0.418 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.656 [0.640, 0.672] | 0.429 [0.411, 0.453] | 0.710 [0.696, 0.724] | 0.761 · 0.535 | 0.716 · 0.618 | 0.542 · 0.503 | 0.647 · 0.227 | 0.628 · 0.361 |
| **six-head small ResNet, SGD, UPGrad** | 0.688 [0.673, 0.703] | 0.384 [0.366, 0.410] | 0.713 [0.698, 0.726] | 0.776 · 0.532 | 0.747 · 0.479 | 0.599 · 0.532 | 0.639 · 0.203 | 0.681 · 0.289 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.516 · 0.501 | 0.343 · 0.006 | 0.430 · 0.501 | 0.516 · 0.123 |
| **six-head small ResNet, SGD, MGDA** | 0.596 · 0.534 | 0.432 · 0.004 | 0.518 · 0.568 | 0.500 · 0.110 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.534 · 0.520 | 0.420 · 0.004 | 0.457 · 0.503 | 0.480 · 0.102 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.522 · 0.386 | 0.410 · 0.005 | 0.446 · 0.541 | 0.508 · 0.101 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.417 · 0.427 | 0.825 · 0.014 | 0.455 · 0.519 | 0.501 · 0.144 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.521 · 0.437 | 0.496 · 0.005 | 0.438 · 0.536 | 0.510 · 0.162 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.511 · 0.458 | 0.434 · 0.004 | 0.479 · 0.515 | 0.481 · 0.121 |
| **six-head small ResNet, SGD, UPGrad** | 0.512 · 0.442 | 0.402 · 0.005 | 0.489 · 0.552 | 0.498 · 0.092 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.645 [0.631, 0.659] | 0.822 [0.812, 0.833] | 0.737 [0.725, 0.749] | 0.598 · 0.861 | 0.675 · 0.850 | 0.559 · 0.908 | 0.679 · 0.776 | 0.685 · 0.860 |
| **six-head small ResNet, SGD, MGDA** | 0.676 [0.660, 0.691] | 0.834 [0.826, 0.842] | 0.740 [0.729, 0.751] | 0.580 · 0.804 | 0.653 · 0.872 | 0.777 · 0.909 | 0.683 · 0.774 | 0.656 · 0.835 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.646 [0.632, 0.661] | 0.815 [0.806, 0.823] | 0.703 [0.689, 0.716] | 0.604 · 0.848 | 0.686 · 0.859 | 0.685 · 0.896 | 0.662 · 0.769 | 0.648 · 0.810 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.676 [0.660, 0.691] | 0.840 [0.832, 0.849] | 0.752 [0.741, 0.762] | 0.608 · 0.810 | 0.684 · 0.875 | 0.728 · 0.908 | 0.633 · 0.771 | 0.731 · 0.865 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.679 [0.662, 0.694] | 0.848 [0.840, 0.855] | 0.762 [0.751, 0.773] | 0.609 · 0.851 | 0.688 · 0.866 | 0.706 · 0.913 | 0.694 · 0.787 | 0.707 · 0.875 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.653 [0.637, 0.670] | 0.822 [0.812, 0.831] | 0.719 [0.706, 0.730] | 0.592 · 0.807 | 0.683 · 0.869 | 0.767 · 0.909 | 0.667 · 0.780 | 0.633 · 0.872 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.682 [0.667, 0.697] | 0.837 [0.828, 0.845] | 0.731 [0.719, 0.743] | 0.665 · 0.818 | 0.689 · 0.855 | 0.721 · 0.894 | 0.662 · 0.808 | 0.679 · 0.873 |
| **six-head small ResNet, SGD, UPGrad** | 0.688 [0.674, 0.702] | 0.853 [0.847, 0.860] | 0.752 [0.741, 0.762] | 0.675 · 0.866 | 0.673 · 0.851 | 0.703 · 0.905 | 0.671 · 0.780 | 0.722 · 0.878 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.498 · 0.549 | 0.577 · 0.954 | 0.511 · 0.487 | 0.459 · 0.707 |
| **six-head small ResNet, SGD, MGDA** | 0.491 · 0.580 | 0.500 · 0.953 | 0.564 · 0.433 | 0.535 · 0.735 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.504 · 0.530 | 0.510 · 0.954 | 0.487 · 0.351 | 0.453 · 0.639 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.488 · 0.551 | 0.461 · 0.953 | 0.517 · 0.454 | 0.502 · 0.697 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.491 · 0.555 | 0.481 · 0.946 | 0.533 · 0.457 | 0.485 · 0.694 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.494 · 0.539 | 0.623 · 0.953 | 0.486 · 0.342 | 0.466 · 0.666 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.464 · 0.515 | 0.541 · 0.964 | 0.536 · 0.396 | 0.530 · 0.707 |
| **six-head small ResNet, SGD, UPGrad** | 0.482 · 0.542 | 0.535 · 0.970 | 0.525 · 0.393 | 0.499 · 0.724 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.572 [0.558, 0.588] | 0.649 [0.630, 0.670] | 0.650 [0.635, 0.665] | 0.552 · 0.708 | 0.591 · 0.657 | 0.500 · 0.792 | 0.575 · 0.553 | 0.600 · 0.621 |
| **six-head small ResNet, SGD, MGDA** | 0.596 [0.578, 0.615] | 0.646 [0.629, 0.666] | 0.623 [0.606, 0.640] | 0.525 · 0.704 | 0.574 · 0.643 | 0.703 · 0.793 | 0.575 · 0.563 | 0.565 · 0.510 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.524 [0.507, 0.541] | 0.568 [0.550, 0.594] | 0.570 [0.551, 0.590] | 0.536 · 0.745 | 0.579 · 0.605 | 0.519 · 0.739 | 0.548 · 0.524 | 0.494 · 0.422 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.590 [0.573, 0.608] | 0.651 [0.633, 0.676] | 0.655 [0.642, 0.669] | 0.556 · 0.696 | 0.578 · 0.676 | 0.681 · 0.756 | 0.496 · 0.551 | 0.646 · 0.615 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.557 [0.538, 0.576] | 0.640 [0.617, 0.669] | 0.651 [0.635, 0.668] | 0.483 · 0.658 | 0.584 · 0.608 | 0.609 · 0.793 | 0.573 · 0.590 | 0.555 · 0.624 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.568 [0.551, 0.586] | 0.604 [0.582, 0.631] | 0.603 [0.587, 0.620] | 0.530 · 0.684 | 0.560 · 0.629 | 0.694 · 0.780 | 0.562 · 0.531 | 0.585 · 0.639 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.598 [0.581, 0.615] | 0.634 [0.618, 0.652] | 0.619 [0.603, 0.634] | 0.583 · 0.709 | 0.593 · 0.626 | 0.703 · 0.717 | 0.524 · 0.557 | 0.591 · 0.621 |
| **six-head small ResNet, SGD, UPGrad** | 0.581 [0.564, 0.598] | 0.656 [0.636, 0.677] | 0.640 [0.625, 0.655] | 0.598 · 0.736 | 0.581 · 0.646 | 0.559 · 0.809 | 0.546 · 0.581 | 0.620 · 0.624 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.498 · 0.549 | 0.511 · 0.487 | 0.459 · 0.707 |
| **six-head small ResNet, SGD, MGDA** | 0.491 · 0.580 | 0.564 · 0.433 | 0.535 · 0.735 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.504 · 0.530 | 0.487 · 0.351 | 0.453 · 0.639 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.488 · 0.551 | 0.517 · 0.454 | 0.502 · 0.697 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.491 · 0.555 | 0.533 · 0.457 | 0.485 · 0.694 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.494 · 0.539 | 0.486 · 0.342 | 0.466 · 0.666 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.464 · 0.515 | 0.536 · 0.396 | 0.530 · 0.707 |
| **six-head small ResNet, SGD, UPGrad** | 0.482 · 0.542 | 0.525 · 0.393 | 0.499 · 0.724 |
