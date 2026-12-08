# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.003, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.003_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.913 [0.901, 0.925] | 0.976 [0.971, 0.981] | 0.990 [0.988, 0.992] | 0.625 · 0.736 | 0.980 · 0.998 | 0.985 · 0.999 | 0.975 · 0.996 | 1.000 · 1.000 |
| **six-head small ResNet, SGD, MGDA** | 0.877 [0.861, 0.893] | 0.929 [0.918, 0.939] | 0.970 [0.965, 0.974] | 0.575 · 0.599 | 0.930 · 0.989 | 0.975 · 0.999 | 0.950 · 0.974 | 0.955 · 0.997 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.874 [0.859, 0.888] | 0.942 [0.932, 0.953] | 0.974 [0.969, 0.979] | 0.590 · 0.658 | 0.955 · 0.997 | 0.970 · 0.999 | 0.940 · 0.953 | 0.915 · 0.996 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.857 [0.841, 0.872] | 0.934 [0.921, 0.946] | 0.972 [0.967, 0.976] | 0.620 · 0.694 | 0.950 · 0.996 | 0.975 · 0.999 | 0.935 · 0.970 | 0.805 · 0.934 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.887 [0.873, 0.900] | 0.961 [0.954, 0.967] | 0.983 [0.980, 0.986] | 0.560 · 0.647 | 0.945 · 0.997 | 0.995 · 1.000 | 0.975 · 0.992 | 0.960 · 0.996 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.869 [0.853, 0.884] | 0.918 [0.906, 0.931] | 0.964 [0.959, 0.970] | 0.590 · 0.665 | 0.975 · 1.000 | 0.950 · 0.998 | 0.940 · 0.943 | 0.890 · 0.947 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.881 [0.865, 0.896] | 0.942 [0.932, 0.952] | 0.973 [0.967, 0.978] | 0.625 · 0.751 | 0.930 · 0.997 | 0.960 · 0.997 | 0.960 · 0.990 | 0.930 · 0.986 |
| **six-head small ResNet, SGD, UPGrad** | 0.851 [0.836, 0.866] | 0.944 [0.937, 0.950] | 0.972 [0.968, 0.975] | 0.480 · 0.594 | 0.990 · 1.000 | 0.974 · 0.997 | 0.970 · 0.989 | 0.840 · 0.977 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.610 [0.597, 0.622] | 0.498 [0.470, 0.528] | 0.667 [0.650, 0.681] | 0.660 · 0.548 | 0.701 · 0.623 | 0.473 · 0.437 | 0.562 · 0.188 | 0.697 · 0.388 |
| **six-head small ResNet, SGD, MGDA** | 0.532 [0.515, 0.548] | 0.392 [0.377, 0.416] | 0.601 [0.586, 0.615] | 0.316 · 0.322 | 0.695 · 0.654 | 0.495 · 0.435 | 0.576 · 0.236 | 0.687 · 0.501 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.632 [0.611, 0.655] | 0.481 [0.457, 0.515] | 0.684 [0.666, 0.701] | 0.556 · 0.502 | 0.701 · 0.619 | 0.645 · 0.489 | 0.515 · 0.200 | 0.690 · 0.404 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.628 [0.614, 0.642] | 0.478 [0.456, 0.510] | 0.658 [0.642, 0.673] | 0.520 · 0.459 | 0.705 · 0.647 | 0.481 · 0.425 | 0.514 · 0.307 | 0.704 · 0.383 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.571 [0.546, 0.598] | 0.443 [0.415, 0.479] | 0.633 [0.612, 0.655] | 0.444 · 0.410 | 0.686 · 0.606 | 0.577 · 0.545 | 0.520 · 0.203 | 0.572 · 0.429 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.603 [0.577, 0.627] | 0.466 [0.439, 0.500] | 0.666 [0.644, 0.686] | 0.518 · 0.484 | 0.699 · 0.630 | 0.660 · 0.556 | 0.489 · 0.189 | 0.605 · 0.481 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.657 [0.640, 0.674] | 0.465 [0.441, 0.502] | 0.676 [0.658, 0.693] | 0.685 · 0.555 | 0.709 · 0.640 | 0.642 · 0.453 | 0.503 · 0.178 | 0.688 · 0.446 |
| **six-head small ResNet, SGD, UPGrad** | 0.605 [0.587, 0.623] | 0.501 [0.475, 0.531] | 0.662 [0.643, 0.680] | 0.667 · 0.575 | 0.707 · 0.612 | 0.488 · 0.410 | 0.484 · 0.195 | 0.693 · 0.476 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.491 · 0.418 | 0.458 · 0.591 | 0.487 · 0.103 |
| **six-head small ResNet, SGD, MGDA** | 0.454 · 0.451 | 0.464 · 0.496 | 0.541 · 0.160 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.485 · 0.474 | 0.514 · 0.542 | 0.530 · 0.116 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.587 · 0.464 | 0.530 · 0.540 | 0.539 · 0.133 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.452 · 0.441 | 0.473 · 0.509 | 0.516 · 0.138 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.467 · 0.495 | 0.461 · 0.492 | 0.526 · 0.140 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.497 · 0.442 | 0.518 · 0.540 | 0.478 · 0.100 |
| **six-head small ResNet, SGD, UPGrad** | 0.495 · 0.519 | 0.422 · 0.552 | 0.493 · 0.085 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.645 [0.632, 0.657] | 0.390 [0.372, 0.419] | 0.700 [0.685, 0.714] | 0.752 · 0.546 | 0.784 · 0.613 | 0.482 · 0.435 | 0.587 · 0.139 | 0.671 · 0.237 |
| **six-head small ResNet, SGD, MGDA** | 0.576 [0.559, 0.591] | 0.344 [0.327, 0.369] | 0.659 [0.642, 0.674] | 0.341 · 0.249 | 0.733 · 0.611 | 0.496 · 0.431 | 0.647 · 0.224 | 0.759 · 0.490 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.701 [0.680, 0.722] | 0.464 [0.441, 0.498] | 0.761 [0.748, 0.774] | 0.592 · 0.457 | 0.784 · 0.608 | 0.721 · 0.484 | 0.578 · 0.198 | 0.775 · 0.400 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.649 [0.635, 0.664] | 0.370 [0.353, 0.396] | 0.687 [0.672, 0.702] | 0.574 · 0.322 | 0.676 · 0.553 | 0.500 · 0.423 | 0.515 · 0.297 | 0.791 · 0.382 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.614 [0.589, 0.640] | 0.365 [0.343, 0.399] | 0.682 [0.661, 0.703] | 0.513 · 0.343 | 0.709 · 0.512 | 0.648 · 0.537 | 0.587 · 0.189 | 0.563 · 0.297 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.678 [0.655, 0.702] | 0.456 [0.430, 0.491] | 0.754 [0.740, 0.769] | 0.586 · 0.462 | 0.787 · 0.618 | 0.725 · 0.547 | 0.570 · 0.183 | 0.681 · 0.478 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.738 [0.722, 0.753] | 0.454 [0.431, 0.487] | 0.755 [0.743, 0.768] | 0.767 · 0.547 | 0.780 · 0.626 | 0.731 · 0.448 | 0.585 · 0.171 | 0.767 · 0.435 |
| **six-head small ResNet, SGD, UPGrad** | 0.659 [0.643, 0.676] | 0.421 [0.399, 0.453] | 0.711 [0.696, 0.726] | 0.747 · 0.568 | 0.795 · 0.601 | 0.519 · 0.394 | 0.577 · 0.188 | 0.671 · 0.293 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.491 · 0.418 | 0.384 · 0.004 | 0.458 · 0.591 | 0.487 · 0.103 |
| **six-head small ResNet, SGD, MGDA** | 0.454 · 0.451 | 0.440 · 0.004 | 0.464 · 0.496 | 0.541 · 0.160 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.485 · 0.474 | 0.470 · 0.005 | 0.514 · 0.542 | 0.530 · 0.116 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.587 · 0.464 | 0.378 · 0.004 | 0.530 · 0.540 | 0.539 · 0.133 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.452 · 0.441 | 0.392 · 0.006 | 0.473 · 0.509 | 0.516 · 0.138 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.467 · 0.495 | 0.482 · 0.006 | 0.461 · 0.492 | 0.526 · 0.140 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.497 · 0.442 | 0.486 · 0.005 | 0.518 · 0.540 | 0.478 · 0.100 |
| **six-head small ResNet, SGD, UPGrad** | 0.495 · 0.519 | 0.434 · 0.007 | 0.422 · 0.552 | 0.493 · 0.085 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.684 [0.666, 0.701] | 0.844 [0.836, 0.853] | 0.749 [0.734, 0.763] | 0.663 · 0.869 | 0.683 · 0.857 | 0.734 · 0.880 | 0.669 · 0.787 | 0.677 · 0.872 |
| **six-head small ResNet, SGD, MGDA** | 0.649 [0.633, 0.666] | 0.828 [0.818, 0.839] | 0.729 [0.717, 0.741] | 0.566 · 0.837 | 0.681 · 0.848 | 0.628 · 0.855 | 0.673 · 0.776 | 0.683 · 0.860 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.655 [0.638, 0.671] | 0.832 [0.822, 0.842] | 0.737 [0.724, 0.750] | 0.624 · 0.860 | 0.682 · 0.858 | 0.711 · 0.908 | 0.667 · 0.785 | 0.604 · 0.794 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.685 [0.669, 0.702] | 0.849 [0.838, 0.860] | 0.750 [0.735, 0.764] | 0.643 · 0.843 | 0.660 · 0.852 | 0.721 · 0.896 | 0.662 · 0.781 | 0.751 · 0.884 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.685 [0.670, 0.702] | 0.823 [0.812, 0.835] | 0.741 [0.730, 0.753] | 0.626 · 0.856 | 0.688 · 0.837 | 0.754 · 0.907 | 0.667 · 0.767 | 0.693 · 0.879 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.669 [0.653, 0.686] | 0.836 [0.827, 0.846] | 0.745 [0.733, 0.758] | 0.656 · 0.859 | 0.695 · 0.845 | 0.703 · 0.903 | 0.671 · 0.800 | 0.643 · 0.818 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.684 [0.669, 0.698] | 0.844 [0.836, 0.853] | 0.757 [0.746, 0.768] | 0.673 · 0.872 | 0.673 · 0.841 | 0.712 · 0.902 | 0.667 · 0.784 | 0.707 · 0.878 |
| **six-head small ResNet, SGD, UPGrad** | 0.696 [0.681, 0.710] | 0.849 [0.841, 0.857] | 0.765 [0.754, 0.776] | 0.676 · 0.835 | 0.683 · 0.880 | 0.753 · 0.900 | 0.648 · 0.788 | 0.716 · 0.879 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.503 · 0.527 | 0.533 · 0.954 | 0.526 · 0.435 | 0.540 · 0.718 |
| **six-head small ResNet, SGD, MGDA** | 0.460 · 0.518 | 0.498 · 0.943 | 0.547 · 0.421 | 0.446 · 0.680 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.465 · 0.550 | 0.545 · 0.967 | 0.528 · 0.451 | 0.488 · 0.678 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.507 · 0.540 | 0.541 · 0.975 | 0.539 · 0.478 | 0.486 · 0.670 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.513 · 0.555 | 0.533 · 0.950 | 0.522 · 0.451 | 0.502 · 0.690 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.480 · 0.545 | 0.613 · 0.963 | 0.534 · 0.454 | 0.499 · 0.698 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.468 · 0.522 | 0.475 · 0.954 | 0.539 · 0.487 | 0.504 · 0.678 |
| **six-head small ResNet, SGD, UPGrad** | 0.514 · 0.572 | 0.488 · 0.949 | 0.508 · 0.460 | 0.511 · 0.742 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.588 [0.566, 0.610] | 0.641 [0.619, 0.668] | 0.637 [0.618, 0.657] | 0.605 · 0.695 | 0.569 · 0.652 | 0.614 · 0.782 | 0.538 · 0.600 | 0.626 · 0.612 |
| **six-head small ResNet, SGD, MGDA** | 0.561 [0.541, 0.579] | 0.617 [0.597, 0.641] | 0.601 [0.582, 0.620] | 0.510 · 0.692 | 0.577 · 0.597 | 0.509 · 0.607 | 0.561 · 0.529 | 0.632 · 0.590 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.589 [0.571, 0.607] | 0.640 [0.619, 0.666] | 0.649 [0.634, 0.665] | 0.564 · 0.736 | 0.588 · 0.619 | 0.651 · 0.800 | 0.562 · 0.546 | 0.601 · 0.629 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.580 [0.561, 0.601] | 0.629 [0.604, 0.663] | 0.632 [0.611, 0.654] | 0.548 · 0.708 | 0.572 · 0.599 | 0.605 · 0.738 | 0.555 · 0.559 | 0.640 · 0.669 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.615 [0.597, 0.633] | 0.647 [0.628, 0.669] | 0.649 [0.634, 0.663] | 0.573 · 0.732 | 0.590 · 0.665 | 0.721 · 0.802 | 0.562 · 0.556 | 0.624 · 0.660 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.595 [0.577, 0.613] | 0.649 [0.631, 0.670] | 0.652 [0.636, 0.669] | 0.593 · 0.734 | 0.584 · 0.640 | 0.658 · 0.788 | 0.562 · 0.574 | 0.611 · 0.618 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.601 [0.585, 0.618] | 0.644 [0.623, 0.670] | 0.654 [0.640, 0.669] | 0.605 · 0.721 | 0.577 · 0.626 | 0.657 · 0.790 | 0.562 · 0.555 | 0.622 · 0.640 |
| **six-head small ResNet, SGD, UPGrad** | 0.598 [0.581, 0.618] | 0.673 [0.655, 0.691] | 0.664 [0.649, 0.681] | 0.612 · 0.741 | 0.572 · 0.680 | 0.642 · 0.765 | 0.532 · 0.599 | 0.626 · 0.621 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.503 · 0.527 | 0.526 · 0.435 | 0.540 · 0.718 |
| **six-head small ResNet, SGD, MGDA** | 0.460 · 0.518 | 0.547 · 0.421 | 0.446 · 0.680 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.465 · 0.550 | 0.528 · 0.451 | 0.488 · 0.678 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.507 · 0.540 | 0.539 · 0.478 | 0.486 · 0.670 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.513 · 0.555 | 0.522 · 0.451 | 0.502 · 0.690 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.480 · 0.545 | 0.534 · 0.454 | 0.499 · 0.698 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.468 · 0.522 | 0.539 · 0.487 | 0.504 · 0.678 |
| **six-head small ResNet, SGD, UPGrad** | 0.514 · 0.572 | 0.508 · 0.460 | 0.511 · 0.742 |
