# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.03_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.890 [0.875, 0.905] | 0.951 [0.942, 0.960] | 0.980 [0.976, 0.984] | 0.600 · 0.700 | 0.965 · 0.993 | 0.980 · 0.999 | 0.945 · 0.967 | 0.960 · 0.996 |
| **six-head small ResNet, SGD, MGDA** | 0.805 [0.785, 0.824] | 0.864 [0.847, 0.880] | 0.935 [0.927, 0.943] | 0.670 · 0.773 | 0.910 · 0.935 | 0.995 · 1.000 | 0.850 · 0.831 | 0.600 · 0.747 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.837 [0.822, 0.852] | 0.904 [0.892, 0.915] | 0.954 [0.947, 0.960] | 0.575 · 0.586 | 0.965 · 0.992 | 0.980 · 0.999 | 0.780 · 0.924 | 0.885 · 0.988 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.859 [0.841, 0.876] | 0.916 [0.903, 0.929] | 0.954 [0.946, 0.962] | 0.640 · 0.671 | 0.975 · 0.992 | 0.990 · 0.997 | 0.860 · 0.916 | 0.830 · 0.982 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.851 [0.835, 0.867] | 0.926 [0.913, 0.938] | 0.962 [0.955, 0.968] | 0.520 · 0.606 | 0.945 · 0.973 | 0.995 · 0.998 | 0.915 · 0.958 | 0.880 · 0.979 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.795 [0.782, 0.809] | 0.884 [0.874, 0.894] | 0.936 [0.930, 0.942] | 0.510 · 0.491 | 0.970 · 0.989 | 1.000 · 1.000 | 0.710 · 0.949 | 0.785 · 0.904 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.845 [0.830, 0.860] | 0.869 [0.855, 0.885] | 0.933 [0.924, 0.941] | 0.580 · 0.590 | 0.985 · 0.995 | 0.965 · 0.990 | 0.810 · 0.931 | 0.885 · 0.993 |
| **six-head small ResNet, SGD, UPGrad** | 0.914 [0.901, 0.928] | 0.967 [0.959, 0.975] | 0.986 [0.983, 0.990] | 0.730 · 0.783 | 0.990 · 0.997 | 1.000 · 1.000 | 0.915 · 0.971 | 0.935 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.626 [0.610, 0.640] | 0.481 [0.459, 0.511] | 0.662 [0.646, 0.676] | 0.635 · 0.537 | 0.688 · 0.610 | 0.495 · 0.555 | 0.561 · 0.217 | 0.713 · 0.424 |
| **six-head small ResNet, SGD, MGDA** | 0.585 [0.562, 0.607] | 0.464 [0.441, 0.496] | 0.625 [0.605, 0.644] | 0.638 · 0.524 | 0.687 · 0.645 | 0.538 · 0.525 | 0.544 · 0.245 | 0.434 · 0.383 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.632 [0.613, 0.649] | 0.482 [0.462, 0.508] | 0.664 [0.646, 0.682] | 0.508 · 0.489 | 0.701 · 0.607 | 0.611 · 0.566 | 0.515 · 0.218 | 0.711 · 0.452 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.634 [0.624, 0.643] | 0.516 [0.498, 0.540] | 0.701 [0.689, 0.712] | 0.662 · 0.627 | 0.701 · 0.584 | 0.500 · 0.709 | 0.535 · 0.244 | 0.699 · 0.399 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.616 [0.594, 0.636] | 0.426 [0.406, 0.455] | 0.658 [0.638, 0.677] | 0.534 · 0.469 | 0.701 · 0.609 | 0.631 · 0.617 | 0.513 · 0.213 | 0.606 · 0.373 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.612 [0.596, 0.628] | 0.511 [0.494, 0.533] | 0.685 [0.670, 0.701] | 0.654 · 0.582 | 0.711 · 0.695 | 0.496 · 0.478 | 0.469 · 0.201 | 0.703 · 0.520 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.647 [0.628, 0.667] | 0.505 [0.485, 0.535] | 0.693 [0.677, 0.708] | 0.562 · 0.552 | 0.693 · 0.639 | 0.616 · 0.465 | 0.539 · 0.320 | 0.677 · 0.472 |
| **six-head small ResNet, SGD, UPGrad** | 0.599 [0.587, 0.611] | 0.475 [0.456, 0.500] | 0.667 [0.652, 0.680] | 0.594 · 0.540 | 0.701 · 0.596 | 0.489 · 0.404 | 0.500 · 0.228 | 0.713 · 0.395 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.556 · 0.432 | 0.474 · 0.548 | 0.475 · 0.109 |
| **six-head small ResNet, SGD, MGDA** | 0.560 · 0.504 | 0.472 · 0.537 | 0.422 · 0.094 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.594 · 0.485 | 0.450 · 0.527 | 0.510 · 0.120 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.604 · 0.555 | 0.442 · 0.546 | 0.489 · 0.095 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.447 · 0.375 | 0.569 · 0.503 | 0.484 · 0.116 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.519 · 0.550 | 0.439 · 0.556 | 0.514 · 0.133 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.535 · 0.498 | 0.538 · 0.549 | 0.510 · 0.115 |
| **six-head small ResNet, SGD, UPGrad** | 0.512 · 0.499 | 0.431 · 0.523 | 0.477 · 0.105 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.660 [0.646, 0.674] | 0.372 [0.354, 0.397] | 0.695 [0.679, 0.710] | 0.724 · 0.508 | 0.695 · 0.414 | 0.496 · 0.551 | 0.616 · 0.210 | 0.737 · 0.312 |
| **six-head small ResNet, SGD, MGDA** | 0.620 [0.599, 0.642] | 0.424 [0.399, 0.456] | 0.681 [0.662, 0.698] | 0.739 · 0.514 | 0.771 · 0.644 | 0.566 · 0.521 | 0.561 · 0.199 | 0.401 · 0.335 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.677 [0.660, 0.695] | 0.433 [0.411, 0.460] | 0.714 [0.698, 0.729] | 0.635 · 0.453 | 0.791 · 0.592 | 0.514 · 0.307 | 0.562 · 0.216 | 0.786 · 0.451 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.689 [0.679, 0.698] | 0.483 [0.463, 0.513] | 0.772 [0.761, 0.782] | 0.727 · 0.548 | 0.791 · 0.581 | 0.500 · 0.701 | 0.577 · 0.233 | 0.788 · 0.399 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.660 [0.639, 0.680] | 0.392 [0.371, 0.420] | 0.726 [0.708, 0.743] | 0.551 · 0.376 | 0.787 · 0.605 | 0.647 · 0.593 | 0.556 · 0.209 | 0.671 · 0.348 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.667 [0.652, 0.682] | 0.489 [0.472, 0.511] | 0.758 [0.745, 0.771] | 0.679 · 0.538 | 0.792 · 0.688 | 0.503 · 0.468 | 0.553 · 0.199 | 0.773 · 0.519 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.688 [0.671, 0.705] | 0.471 [0.449, 0.503] | 0.750 [0.736, 0.763] | 0.538 · 0.510 | 0.768 · 0.627 | 0.660 · 0.412 | 0.580 · 0.318 | 0.759 · 0.472 |
| **six-head small ResNet, SGD, UPGrad** | 0.620 [0.607, 0.632] | 0.333 [0.321, 0.351] | 0.668 [0.653, 0.683] | 0.598 · 0.491 | 0.750 · 0.448 | 0.493 · 0.401 | 0.588 · 0.223 | 0.666 · 0.223 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.556 · 0.432 | 0.406 · 0.005 | 0.474 · 0.548 | 0.475 · 0.109 |
| **six-head small ResNet, SGD, MGDA** | 0.560 · 0.504 | 0.386 · 0.004 | 0.472 · 0.537 | 0.422 · 0.094 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.594 · 0.485 | 0.908 · 0.048 | 0.450 · 0.527 | 0.510 · 0.120 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.604 · 0.555 | 0.484 · 0.013 | 0.442 · 0.546 | 0.489 · 0.095 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.447 · 0.375 | 0.456 · 0.020 | 0.569 · 0.503 | 0.484 · 0.116 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.519 · 0.550 | 0.446 · 0.006 | 0.439 · 0.556 | 0.514 · 0.133 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.535 · 0.498 | 0.394 · 0.012 | 0.538 · 0.549 | 0.510 · 0.115 |
| **six-head small ResNet, SGD, UPGrad** | 0.512 · 0.499 | 0.327 · 0.005 | 0.431 · 0.523 | 0.477 · 0.105 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.699 [0.687, 0.711] | 0.833 [0.825, 0.841] | 0.736 [0.726, 0.747] | 0.694 · 0.841 | 0.688 · 0.869 | 0.736 · 0.874 | 0.654 · 0.769 | 0.712 · 0.837 |
| **six-head small ResNet, SGD, MGDA** | 0.641 [0.622, 0.659] | 0.832 [0.821, 0.844] | 0.728 [0.714, 0.741] | 0.580 · 0.853 | 0.642 · 0.856 | 0.631 · 0.861 | 0.690 · 0.770 | 0.643 · 0.837 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.692 [0.677, 0.706] | 0.843 [0.834, 0.852] | 0.747 [0.736, 0.759] | 0.646 · 0.817 | 0.699 · 0.867 | 0.769 · 0.909 | 0.673 · 0.822 | 0.695 · 0.808 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.686 [0.671, 0.702] | 0.834 [0.824, 0.845] | 0.749 [0.735, 0.762] | 0.665 · 0.809 | 0.672 · 0.866 | 0.727 · 0.905 | 0.673 · 0.772 | 0.711 · 0.866 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.650 [0.633, 0.667] | 0.802 [0.792, 0.814] | 0.703 [0.688, 0.717] | 0.668 · 0.807 | 0.664 · 0.866 | 0.593 · 0.724 | 0.662 · 0.778 | 0.689 · 0.841 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.669 [0.655, 0.683] | 0.826 [0.815, 0.838] | 0.728 [0.716, 0.740] | 0.605 · 0.824 | 0.682 · 0.859 | 0.673 · 0.889 | 0.665 · 0.795 | 0.716 · 0.872 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.662 [0.644, 0.679] | 0.833 [0.822, 0.844] | 0.737 [0.721, 0.753] | 0.642 · 0.845 | 0.646 · 0.857 | 0.682 · 0.871 | 0.658 · 0.787 | 0.711 · 0.865 |
| **six-head small ResNet, SGD, UPGrad** | 0.705 [0.694, 0.716] | 0.857 [0.848, 0.866] | 0.764 [0.753, 0.775] | 0.672 · 0.866 | 0.684 · 0.873 | 0.765 · 0.917 | 0.675 · 0.792 | 0.733 · 0.877 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.508 · 0.562 | 0.490 · 0.946 | 0.531 · 0.418 | 0.505 · 0.698 |
| **six-head small ResNet, SGD, MGDA** | 0.489 · 0.563 | 0.483 · 0.981 | 0.498 · 0.403 | 0.481 · 0.674 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.500 · 0.539 | 0.570 · 0.973 | 0.517 · 0.377 | 0.531 · 0.738 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.480 · 0.528 | 0.535 · 0.952 | 0.511 · 0.458 | 0.516 · 0.711 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.473 · 0.517 | 0.631 · 0.949 | 0.466 · 0.335 | 0.524 · 0.709 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.488 · 0.519 | 0.543 · 0.947 | 0.528 · 0.424 | 0.456 · 0.701 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.491 · 0.534 | 0.539 · 0.948 | 0.524 · 0.425 | 0.461 · 0.656 |
| **six-head small ResNet, SGD, UPGrad** | 0.490 · 0.548 | 0.496 · 0.969 | 0.513 · 0.404 | 0.537 · 0.706 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.593 [0.577, 0.609] | 0.637 [0.619, 0.657] | 0.621 [0.606, 0.636] | 0.623 · 0.691 | 0.584 · 0.646 | 0.630 · 0.708 | 0.495 · 0.532 | 0.621 · 0.632 |
| **six-head small ResNet, SGD, MGDA** | 0.554 [0.532, 0.576] | 0.611 [0.593, 0.635] | 0.612 [0.594, 0.630] | 0.520 · 0.682 | 0.581 · 0.617 | 0.524 · 0.632 | 0.572 · 0.558 | 0.555 · 0.504 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.616 [0.600, 0.632] | 0.664 [0.650, 0.681] | 0.648 [0.633, 0.663] | 0.597 · 0.735 | 0.596 · 0.648 | 0.696 · 0.793 | 0.561 · 0.556 | 0.664 · 0.629 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.586 [0.568, 0.603] | 0.647 [0.627, 0.672] | 0.647 [0.628, 0.665] | 0.596 · 0.696 | 0.583 · 0.658 | 0.602 · 0.768 | 0.539 · 0.538 | 0.630 · 0.654 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.552 [0.533, 0.571] | 0.604 [0.584, 0.627] | 0.583 [0.563, 0.603] | 0.588 · 0.724 | 0.514 · 0.623 | 0.526 · 0.532 | 0.517 · 0.538 | 0.660 · 0.590 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.560 [0.544, 0.576] | 0.615 [0.593, 0.642] | 0.606 [0.589, 0.622] | 0.531 · 0.681 | 0.579 · 0.655 | 0.500 · 0.776 | 0.562 · 0.569 | 0.626 · 0.610 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.557 [0.536, 0.575] | 0.602 [0.577, 0.632] | 0.616 [0.594, 0.639] | 0.545 · 0.673 | 0.553 · 0.601 | 0.524 · 0.732 | 0.562 · 0.565 | 0.652 · 0.569 |
| **six-head small ResNet, SGD, UPGrad** | 0.610 [0.597, 0.623] | 0.653 [0.635, 0.678] | 0.649 [0.634, 0.666] | 0.593 · 0.711 | 0.578 · 0.658 | 0.690 · 0.789 | 0.561 · 0.560 | 0.633 · 0.639 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.508 · 0.562 | 0.531 · 0.418 | 0.505 · 0.698 |
| **six-head small ResNet, SGD, MGDA** | 0.489 · 0.563 | 0.498 · 0.403 | 0.481 · 0.674 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.500 · 0.539 | 0.517 · 0.377 | 0.531 · 0.738 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.480 · 0.528 | 0.511 · 0.458 | 0.516 · 0.711 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.473 · 0.517 | 0.466 · 0.335 | 0.524 · 0.709 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.488 · 0.519 | 0.528 · 0.424 | 0.456 · 0.701 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.491 · 0.534 | 0.524 · 0.425 | 0.461 · 0.656 |
| **six-head small ResNet, SGD, UPGrad** | 0.490 · 0.548 | 0.513 · 0.404 | 0.537 · 0.706 |
