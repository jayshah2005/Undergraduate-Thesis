# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.003`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on folds 4, 5; seeds 0–4 on folds 1, 2, 3
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.891 [0.880, 0.902] | 0.968 [0.963, 0.973] | 0.988 [0.986, 0.990] | 0.555 · 0.751 | 0.980 · 0.998 | 0.980 · 0.999 | 0.960 · 0.993 | 0.980 · 0.999 |
| **six-head small ResNet, AdamW, MGDA** | 0.773 [0.753, 0.791] | 0.800 [0.785, 0.817] | 0.904 [0.894, 0.913] | 0.475 · 0.616 | 0.925 · 0.945 | 0.955 · 0.993 | 0.840 · 0.862 | 0.670 · 0.892 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.806 [0.787, 0.826] | 0.836 [0.818, 0.855] | 0.911 [0.903, 0.919] | 0.605 · 0.617 | 0.895 · 0.933 | 0.975 · 0.997 | 0.885 · 0.914 | 0.670 · 0.952 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.841 [0.825, 0.858] | 0.823 [0.807, 0.842] | 0.918 [0.911, 0.925] | 0.570 · 0.624 | 0.950 · 0.968 | 0.970 · 0.997 | 0.950 · 0.976 | 0.765 · 0.921 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.888 [0.872, 0.904] | 0.868 [0.846, 0.892] | 0.942 [0.931, 0.952] | 0.705 · 0.731 | 0.955 · 0.980 | 0.945 · 0.982 | 0.950 · 0.983 | 0.885 · 0.953 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.712 [0.695, 0.729] | 0.827 [0.816, 0.839] | 0.901 [0.894, 0.908] | 0.550 · 0.620 | 0.990 · 0.998 | 0.995 · 1.000 | 0.525 · 0.813 | 0.505 · 0.710 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.836 [0.820, 0.853] | 0.932 [0.922, 0.941] | 0.969 [0.963, 0.973] | 0.540 · 0.656 | 0.990 · 0.994 | 0.985 · 0.997 | 0.960 · 0.971 | 0.710 · 0.899 |
| **six-head small ResNet, AdamW, UPGrad** | 0.866 [0.852, 0.880] | 0.943 [0.936, 0.951] | 0.973 [0.969, 0.977] | 0.505 · 0.625 | 0.955 · 0.986 | 0.990 · 1.000 | 0.945 · 0.990 | 0.935 · 0.997 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.564 [0.547, 0.583] | 0.475 [0.449, 0.502] | 0.627 [0.613, 0.641] | 0.564 · 0.532 | 0.613 · 0.649 | 0.503 · 0.455 | 0.542 · 0.257 | 0.708 · 0.438 |
| **six-head small ResNet, AdamW, MGDA** | 0.607 [0.585, 0.627] | 0.443 [0.415, 0.480] | 0.617 [0.596, 0.637] | 0.617 · 0.480 | 0.701 · 0.628 | 0.495 · 0.343 | 0.542 · 0.259 | 0.576 · 0.410 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.660 [0.646, 0.673] | 0.512 [0.491, 0.535] | 0.688 [0.673, 0.702] | 0.670 · 0.641 | 0.695 · 0.555 | 0.615 · 0.504 | 0.515 · 0.217 | 0.708 · 0.438 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.615 [0.599, 0.629] | 0.453 [0.435, 0.480] | 0.662 [0.645, 0.680] | 0.648 · 0.473 | 0.693 · 0.628 | 0.497 · 0.498 | 0.556 · 0.194 | 0.699 · 0.382 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.593 [0.573, 0.611] | 0.429 [0.405, 0.466] | 0.626 [0.606, 0.645] | 0.570 · 0.495 | 0.701 · 0.653 | 0.496 · 0.470 | 0.546 · 0.252 | 0.669 · 0.431 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.615 [0.597, 0.633] | 0.455 [0.441, 0.477] | 0.653 [0.641, 0.664] | 0.589 · 0.556 | 0.686 · 0.638 | 0.517 · 0.553 | 0.427 · 0.161 | 0.690 · 0.422 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.651 [0.634, 0.667] | 0.467 [0.442, 0.499] | 0.670 [0.654, 0.686] | 0.680 · 0.551 | 0.672 · 0.594 | 0.633 · 0.552 | 0.502 · 0.225 | 0.679 · 0.382 |
| **six-head small ResNet, AdamW, UPGrad** | 0.621 [0.607, 0.636] | 0.506 [0.483, 0.530] | 0.669 [0.655, 0.682] | 0.631 · 0.578 | 0.701 · 0.621 | 0.530 · 0.506 | 0.550 · 0.235 | 0.709 · 0.413 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.424 · 0.398 | 0.435 · 0.570 | 0.509 · 0.100 |
| **six-head small ResNet, AdamW, MGDA** | 0.584 · 0.503 | 0.461 · 0.497 | 0.517 · 0.123 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.509 · 0.564 | 0.566 · 0.517 | 0.496 · 0.219 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.488 · 0.412 | 0.450 · 0.488 | 0.493 · 0.092 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.520 · 0.393 | 0.433 · 0.494 | 0.536 · 0.131 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.554 · 0.466 | 0.481 · 0.485 | 0.504 · 0.115 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.572 · 0.427 | 0.471 · 0.525 | 0.489 · 0.100 |
| **six-head small ResNet, AdamW, UPGrad** | 0.518 · 0.476 | 0.452 · 0.568 | 0.492 · 0.112 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.617 [0.599, 0.634] | 0.388 [0.370, 0.415] | 0.700 [0.686, 0.712] | 0.653 · 0.516 | 0.586 · 0.389 | 0.505 · 0.452 | 0.633 · 0.254 | 0.795 · 0.438 |
| **six-head small ResNet, AdamW, MGDA** | 0.660 [0.640, 0.679] | 0.418 [0.392, 0.453] | 0.700 [0.682, 0.716] | 0.715 · 0.464 | 0.791 · 0.623 | 0.496 · 0.338 | 0.576 · 0.236 | 0.639 · 0.392 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.685 [0.669, 0.699] | 0.410 [0.391, 0.437] | 0.718 [0.704, 0.732] | 0.757 · 0.636 | 0.773 · 0.551 | 0.532 · 0.280 | 0.495 · 0.168 | 0.785 · 0.435 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.658 [0.643, 0.672] | 0.358 [0.346, 0.377] | 0.703 [0.690, 0.716] | 0.738 · 0.451 | 0.783 · 0.628 | 0.527 · 0.486 | 0.639 · 0.192 | 0.631 · 0.200 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.649 [0.630, 0.666] | 0.365 [0.342, 0.398] | 0.676 [0.656, 0.694] | 0.654 · 0.413 | 0.787 · 0.639 | 0.454 · 0.346 | 0.636 · 0.236 | 0.726 · 0.411 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.674 [0.657, 0.690] | 0.435 [0.422, 0.459] | 0.722 [0.712, 0.732] | 0.687 · 0.540 | 0.775 · 0.630 | 0.526 · 0.437 | 0.463 · 0.160 | 0.775 · 0.422 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.685 [0.669, 0.700] | 0.356 [0.345, 0.372] | 0.702 [0.690, 0.714] | 0.773 · 0.539 | 0.586 · 0.280 | 0.657 · 0.544 | 0.554 · 0.224 | 0.760 · 0.381 |
| **six-head small ResNet, AdamW, UPGrad** | 0.655 [0.639, 0.671] | 0.385 [0.368, 0.412] | 0.694 [0.680, 0.709] | 0.741 · 0.572 | 0.750 · 0.474 | 0.540 · 0.502 | 0.549 · 0.135 | 0.724 · 0.374 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.424 · 0.398 | 0.442 · 0.005 | 0.435 · 0.570 | 0.509 · 0.100 |
| **six-head small ResNet, AdamW, MGDA** | 0.584 · 0.503 | 0.478 · 0.005 | 0.461 · 0.497 | 0.517 · 0.123 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.509 · 0.564 | 0.869 · 0.050 | 0.566 · 0.517 | 0.496 · 0.219 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.488 · 0.412 | 0.398 · 0.010 | 0.450 · 0.488 | 0.493 · 0.092 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.520 · 0.393 | 0.438 · 0.004 | 0.433 · 0.494 | 0.536 · 0.131 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.554 · 0.466 | 0.478 · 0.009 | 0.481 · 0.485 | 0.504 · 0.115 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.572 · 0.427 | 0.404 · 0.005 | 0.471 · 0.525 | 0.489 · 0.100 |
| **six-head small ResNet, AdamW, UPGrad** | 0.518 · 0.476 | 0.371 · 0.004 | 0.452 · 0.568 | 0.492 · 0.112 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.681 [0.670, 0.693] | 0.838 [0.830, 0.847] | 0.755 [0.745, 0.764] | 0.678 · 0.872 | 0.677 · 0.868 | 0.710 · 0.862 | 0.658 · 0.775 | 0.711 · 0.882 |
| **six-head small ResNet, AdamW, MGDA** | 0.669 [0.656, 0.682] | 0.824 [0.813, 0.836] | 0.729 [0.716, 0.742] | 0.608 · 0.854 | 0.684 · 0.853 | 0.726 · 0.879 | 0.660 · 0.769 | 0.657 · 0.830 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.654 [0.642, 0.667] | 0.821 [0.812, 0.832] | 0.715 [0.705, 0.725] | 0.619 · 0.802 | 0.614 · 0.829 | 0.665 · 0.876 | 0.658 · 0.781 | 0.700 · 0.842 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.662 [0.645, 0.679] | 0.839 [0.829, 0.850] | 0.749 [0.735, 0.762] | 0.659 · 0.840 | 0.671 · 0.870 | 0.734 · 0.907 | 0.663 · 0.784 | 0.588 · 0.759 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.649 [0.631, 0.666] | 0.830 [0.821, 0.840] | 0.727 [0.714, 0.740] | 0.687 · 0.886 | 0.635 · 0.874 | 0.664 · 0.880 | 0.602 · 0.736 | 0.673 · 0.854 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.692 [0.679, 0.705] | 0.849 [0.843, 0.856] | 0.758 [0.748, 0.766] | 0.706 · 0.820 | 0.677 · 0.879 | 0.671 · 0.908 | 0.679 · 0.801 | 0.725 · 0.883 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.688 [0.673, 0.704] | 0.850 [0.841, 0.859] | 0.755 [0.743, 0.767] | 0.696 · 0.862 | 0.684 · 0.870 | 0.692 · 0.874 | 0.644 · 0.804 | 0.724 · 0.857 |
| **six-head small ResNet, AdamW, UPGrad** | 0.686 [0.671, 0.700] | 0.843 [0.835, 0.851] | 0.749 [0.738, 0.761] | 0.654 · 0.855 | 0.680 · 0.857 | 0.744 · 0.907 | 0.671 · 0.776 | 0.694 · 0.872 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.477 · 0.540 | 0.496 · 0.923 | 0.511 · 0.357 | 0.460 · 0.692 |
| **six-head small ResNet, AdamW, MGDA** | 0.501 · 0.524 | 0.492 · 0.955 | 0.518 · 0.405 | 0.490 · 0.733 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.514 · 0.580 | 0.518 · 0.953 | 0.520 · 0.371 | 0.455 · 0.701 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.488 · 0.572 | 0.493 · 0.951 | 0.527 · 0.440 | 0.488 · 0.740 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.490 · 0.539 | 0.693 · 0.947 | 0.503 · 0.387 | 0.456 · 0.693 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.538 · 0.583 | 0.498 · 0.952 | 0.528 · 0.389 | 0.438 · 0.689 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.518 · 0.563 | 0.529 · 0.965 | 0.511 · 0.406 | 0.522 · 0.747 |
| **six-head small ResNet, AdamW, UPGrad** | 0.479 · 0.550 | 0.492 · 0.946 | 0.516 · 0.385 | 0.525 · 0.704 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.574 [0.560, 0.589] | 0.642 [0.622, 0.670] | 0.638 [0.623, 0.652] | 0.595 · 0.752 | 0.571 · 0.629 | 0.567 · 0.775 | 0.549 · 0.530 | 0.630 · 0.657 |
| **six-head small ResNet, AdamW, MGDA** | 0.604 [0.588, 0.620] | 0.638 [0.614, 0.665] | 0.626 [0.610, 0.642] | 0.583 · 0.708 | 0.578 · 0.612 | 0.665 · 0.746 | 0.563 · 0.520 | 0.621 · 0.633 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.583 [0.569, 0.597] | 0.624 [0.606, 0.645] | 0.606 [0.593, 0.619] | 0.593 · 0.726 | 0.592 · 0.689 | 0.500 · 0.685 | 0.549 · 0.576 | 0.662 · 0.508 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.582 [0.562, 0.602] | 0.665 [0.639, 0.695] | 0.663 [0.645, 0.681] | 0.584 · 0.734 | 0.569 · 0.667 | 0.614 · 0.782 | 0.533 · 0.555 | 0.637 · 0.653 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.562 [0.541, 0.581] | 0.617 [0.594, 0.645] | 0.602 [0.585, 0.621] | 0.613 · 0.726 | 0.579 · 0.680 | 0.512 · 0.678 | 0.547 · 0.517 | 0.573 · 0.544 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.587 [0.571, 0.603] | 0.643 [0.625, 0.664] | 0.640 [0.626, 0.655] | 0.653 · 0.696 | 0.571 · 0.663 | 0.504 · 0.771 | 0.568 · 0.581 | 0.629 · 0.653 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.577 [0.560, 0.595] | 0.659 [0.636, 0.685] | 0.648 [0.631, 0.664] | 0.630 · 0.753 | 0.568 · 0.681 | 0.546 · 0.728 | 0.487 · 0.524 | 0.652 · 0.634 |
| **six-head small ResNet, AdamW, UPGrad** | 0.589 [0.570, 0.607] | 0.640 [0.616, 0.666] | 0.631 [0.614, 0.647] | 0.575 · 0.721 | 0.578 · 0.597 | 0.637 · 0.777 | 0.545 · 0.541 | 0.634 · 0.625 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.477 · 0.540 | 0.511 · 0.357 | 0.460 · 0.692 |
| **six-head small ResNet, AdamW, MGDA** | 0.501 · 0.524 | 0.518 · 0.405 | 0.490 · 0.733 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.514 · 0.580 | 0.520 · 0.371 | 0.455 · 0.701 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.488 · 0.572 | 0.527 · 0.440 | 0.488 · 0.740 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.490 · 0.539 | 0.503 · 0.387 | 0.456 · 0.693 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.538 · 0.583 | 0.528 · 0.389 | 0.438 · 0.689 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.518 · 0.563 | 0.511 · 0.406 | 0.522 · 0.747 |
| **six-head small ResNet, AdamW, UPGrad** | 0.479 · 0.550 | 0.516 · 0.385 | 0.525 · 0.704 |
