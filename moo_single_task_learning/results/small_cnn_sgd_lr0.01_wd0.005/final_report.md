# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.01, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.01_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, MGDA: seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.864 [0.850, 0.879] | 0.890 [0.874, 0.908] | 0.961 [0.954, 0.967] | 0.570 · 0.681 | 0.935 · 0.970 | 0.980 · 0.995 | 0.950 · 0.943 | 0.885 · 0.890 |
| **six-head CNN, SGD, MGDA** | 0.878 [0.862, 0.893] | 0.932 [0.920, 0.943] | 0.964 [0.958, 0.970] | 0.665 · 0.693 | 0.900 · 0.962 | 0.975 · 0.999 | 0.900 · 0.958 | 0.950 · 0.993 |
| **six-head CNN, SGD, MGDA-GN** | 0.888 [0.875, 0.900] | 0.922 [0.908, 0.936] | 0.967 [0.961, 0.972] | 0.580 · 0.635 | 0.915 · 0.985 | 0.995 · 1.000 | 0.970 · 0.995 | 0.980 · 1.000 |
| **six-head CNN, SGD, MGDA-LN** | 0.843 [0.827, 0.860] | 0.911 [0.896, 0.925] | 0.962 [0.956, 0.968] | 0.625 · 0.702 | 0.910 · 0.962 | 0.965 · 0.995 | 0.900 · 0.928 | 0.815 · 0.974 |
| **six-head CNN, SGD, MGDA-LGN** | 0.879 [0.866, 0.892] | 0.943 [0.934, 0.950] | 0.974 [0.970, 0.977] | 0.540 · 0.612 | 0.970 · 0.990 | 0.990 · 1.000 | 0.905 · 0.959 | 0.990 · 0.999 |
| **six-head CNN, SGD, SVD-PGA** | 0.868 [0.852, 0.884] | 0.903 [0.886, 0.921] | 0.961 [0.954, 0.968] | 0.585 · 0.630 | 0.945 · 0.998 | 0.985 · 1.000 | 0.935 · 0.983 | 0.890 · 0.969 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.890 [0.876, 0.903] | 0.949 [0.940, 0.958] | 0.978 [0.973, 0.982] | 0.615 · 0.682 | 0.920 · 0.994 | 0.979 · 0.995 | 0.960 · 0.978 | 0.975 · 0.998 |
| **six-head CNN, SGD, UPGrad** | 0.896 [0.884, 0.909] | 0.945 [0.931, 0.959] | 0.980 [0.975, 0.983] | 0.655 · 0.721 | 0.975 · 0.994 | 0.995 · 0.999 | 0.940 · 0.976 | 0.915 · 0.958 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.616 [0.601, 0.629] | 0.507 [0.486, 0.536] | 0.687 [0.674, 0.699] | 0.522 · 0.593 | 0.701 · 0.611 | 0.517 · 0.436 | 0.563 · 0.201 | 0.687 · 0.416 |
| **six-head CNN, SGD, MGDA** | 0.632 [0.618, 0.646] | 0.460 [0.442, 0.484] | 0.665 [0.652, 0.678] | 0.639 · 0.503 | 0.701 · 0.629 | 0.530 · 0.603 | 0.578 · 0.256 | 0.708 · 0.455 |
| **six-head CNN, SGD, MGDA-GN** | 0.592 [0.569, 0.613] | 0.399 [0.384, 0.422] | 0.609 [0.591, 0.626] | 0.518 · 0.504 | 0.686 · 0.545 | 0.550 · 0.459 | 0.552 · 0.278 | 0.632 · 0.392 |
| **six-head CNN, SGD, MGDA-LN** | 0.645 [0.631, 0.659] | 0.488 [0.464, 0.519] | 0.692 [0.678, 0.705] | 0.676 · 0.542 | 0.701 · 0.635 | 0.539 · 0.515 | 0.499 · 0.242 | 0.708 · 0.450 |
| **six-head CNN, SGD, MGDA-LGN** | 0.658 [0.640, 0.676] | 0.499 [0.472, 0.535] | 0.697 [0.678, 0.715] | 0.623 · 0.502 | 0.693 · 0.630 | 0.651 · 0.544 | 0.490 · 0.192 | 0.694 · 0.429 |
| **six-head CNN, SGD, SVD-PGA** | 0.586 [0.568, 0.603] | 0.431 [0.408, 0.466] | 0.646 [0.628, 0.664] | 0.541 · 0.530 | 0.678 · 0.595 | 0.495 · 0.470 | 0.543 · 0.264 | 0.686 · 0.409 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.627 [0.612, 0.643] | 0.422 [0.406, 0.449] | 0.651 [0.636, 0.667] | 0.676 · 0.501 | 0.701 · 0.636 | 0.558 · 0.521 | 0.491 · 0.225 | 0.704 · 0.461 |
| **six-head CNN, SGD, UPGrad** | 0.624 [0.610, 0.637] | 0.514 [0.494, 0.537] | 0.687 [0.674, 0.699] | 0.655 · 0.548 | 0.709 · 0.632 | 0.516 · 0.415 | 0.551 · 0.246 | 0.662 · 0.381 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.498 · 0.520 | 0.524 · 0.548 | 0.499 · 0.125 |
| **six-head CNN, SGD, MGDA** | 0.509 · 0.429 | 0.513 · 0.495 | 0.489 · 0.128 |
| **six-head CNN, SGD, MGDA-GN** | 0.473 · 0.380 | 0.475 · 0.439 | 0.496 · 0.105 |
| **six-head CNN, SGD, MGDA-LN** | 0.627 · 0.489 | 0.426 · 0.513 | 0.498 · 0.142 |
| **six-head CNN, SGD, MGDA-LGN** | 0.517 · 0.493 | 0.557 · 0.539 | 0.484 · 0.105 |
| **six-head CNN, SGD, SVD-PGA** | 0.502 · 0.449 | 0.432 · 0.443 | 0.555 · 0.211 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.516 · 0.460 | 0.439 · 0.416 | 0.500 · 0.115 |
| **six-head CNN, SGD, UPGrad** | 0.499 · 0.490 | 0.474 · 0.564 | 0.482 · 0.105 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.676 [0.663, 0.690] | 0.489 [0.467, 0.519] | 0.753 [0.740, 0.763] | 0.571 · 0.584 | 0.784 · 0.597 | 0.567 · 0.433 | 0.623 · 0.195 | 0.762 · 0.406 |
| **six-head CNN, SGD, MGDA** | 0.698 [0.685, 0.711] | 0.446 [0.427, 0.471] | 0.747 [0.735, 0.757] | 0.735 · 0.493 | 0.787 · 0.616 | 0.532 · 0.596 | 0.644 · 0.251 | 0.795 · 0.452 |
| **six-head CNN, SGD, MGDA-GN** | 0.670 [0.649, 0.690] | 0.382 [0.367, 0.406] | 0.699 [0.685, 0.713] | 0.617 · 0.491 | 0.775 · 0.531 | 0.589 · 0.453 | 0.636 · 0.261 | 0.716 · 0.385 |
| **six-head CNN, SGD, MGDA-LN** | 0.704 [0.691, 0.718] | 0.473 [0.447, 0.506] | 0.769 [0.758, 0.780] | 0.764 · 0.531 | 0.791 · 0.622 | 0.549 · 0.507 | 0.541 · 0.233 | 0.788 · 0.447 |
| **six-head CNN, SGD, MGDA-LGN** | 0.722 [0.703, 0.740] | 0.479 [0.450, 0.515] | 0.757 [0.740, 0.773] | 0.686 · 0.471 | 0.783 · 0.616 | 0.708 · 0.539 | 0.529 · 0.174 | 0.779 · 0.426 |
| **six-head CNN, SGD, SVD-PGA** | 0.653 [0.636, 0.669] | 0.400 [0.376, 0.433] | 0.715 [0.700, 0.729] | 0.625 · 0.429 | 0.760 · 0.580 | 0.496 · 0.462 | 0.624 · 0.249 | 0.772 · 0.404 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.698 [0.682, 0.714] | 0.410 [0.394, 0.437] | 0.736 [0.724, 0.747] | 0.761 · 0.491 | 0.776 · 0.619 | 0.573 · 0.506 | 0.576 · 0.211 | 0.791 · 0.459 |
| **six-head CNN, SGD, UPGrad** | 0.699 [0.686, 0.711] | 0.501 [0.479, 0.526] | 0.763 [0.751, 0.774] | 0.747 · 0.535 | 0.788 · 0.627 | 0.569 · 0.408 | 0.630 · 0.242 | 0.734 · 0.367 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.498 · 0.520 | 0.430 · 0.004 | 0.524 · 0.548 | 0.499 · 0.125 |
| **six-head CNN, SGD, MGDA** | 0.509 · 0.429 | 0.494 · 0.004 | 0.513 · 0.495 | 0.489 · 0.128 |
| **six-head CNN, SGD, MGDA-GN** | 0.473 · 0.380 | 0.456 · 0.005 | 0.475 · 0.439 | 0.496 · 0.105 |
| **six-head CNN, SGD, MGDA-LN** | 0.627 · 0.489 | 0.494 · 0.006 | 0.426 · 0.513 | 0.498 · 0.142 |
| **six-head CNN, SGD, MGDA-LGN** | 0.517 · 0.493 | 0.474 · 0.005 | 0.557 · 0.539 | 0.484 · 0.105 |
| **six-head CNN, SGD, SVD-PGA** | 0.502 · 0.449 | 0.466 · 0.005 | 0.432 · 0.443 | 0.555 · 0.211 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.516 · 0.460 | 0.488 · 0.006 | 0.439 · 0.416 | 0.500 · 0.115 |
| **six-head CNN, SGD, UPGrad** | 0.499 · 0.490 | 0.486 · 0.006 | 0.474 · 0.564 | 0.482 · 0.105 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.684 [0.671, 0.697] | 0.846 [0.837, 0.855] | 0.753 [0.743, 0.763] | 0.667 · 0.827 | 0.691 · 0.864 | 0.692 · 0.915 | 0.665 · 0.798 | 0.727 · 0.875 |
| **six-head CNN, SGD, MGDA** | 0.689 [0.672, 0.704] | 0.840 [0.831, 0.850] | 0.738 [0.725, 0.751] | 0.679 · 0.857 | 0.676 · 0.839 | 0.750 · 0.901 | 0.654 · 0.769 | 0.683 · 0.861 |
| **six-head CNN, SGD, MGDA-GN** | 0.696 [0.684, 0.709] | 0.833 [0.821, 0.844] | 0.749 [0.739, 0.758] | 0.677 · 0.817 | 0.660 · 0.819 | 0.751 · 0.910 | 0.671 · 0.779 | 0.729 · 0.876 |
| **six-head CNN, SGD, MGDA-LN** | 0.656 [0.643, 0.670] | 0.829 [0.819, 0.842] | 0.730 [0.717, 0.742] | 0.615 · 0.795 | 0.634 · 0.870 | 0.741 · 0.902 | 0.660 · 0.783 | 0.663 · 0.869 |
| **six-head CNN, SGD, MGDA-LGN** | 0.697 [0.684, 0.711] | 0.831 [0.822, 0.842] | 0.749 [0.739, 0.760] | 0.677 · 0.835 | 0.668 · 0.827 | 0.773 · 0.907 | 0.673 · 0.768 | 0.706 · 0.859 |
| **six-head CNN, SGD, SVD-PGA** | 0.701 [0.688, 0.714] | 0.837 [0.826, 0.849] | 0.758 [0.746, 0.769] | 0.655 · 0.823 | 0.677 · 0.852 | 0.771 · 0.909 | 0.665 · 0.780 | 0.735 · 0.869 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.688 [0.675, 0.701] | 0.831 [0.824, 0.840] | 0.738 [0.726, 0.750] | 0.668 · 0.829 | 0.687 · 0.847 | 0.714 · 0.880 | 0.662 · 0.777 | 0.713 · 0.866 |
| **six-head CNN, SGD, UPGrad** | 0.685 [0.672, 0.699] | 0.851 [0.844, 0.858] | 0.755 [0.744, 0.765] | 0.676 · 0.850 | 0.694 · 0.864 | 0.688 · 0.910 | 0.675 · 0.799 | 0.715 · 0.879 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.489 · 0.544 | 0.543 · 0.965 | 0.508 · 0.413 | 0.468 · 0.653 |
| **six-head CNN, SGD, MGDA** | 0.521 · 0.556 | 0.543 · 0.973 | 0.524 · 0.381 | 0.500 · 0.687 |
| **six-head CNN, SGD, MGDA-GN** | 0.493 · 0.537 | 0.539 · 0.959 | 0.505 · 0.418 | 0.513 · 0.683 |
| **six-head CNN, SGD, MGDA-LN** | 0.482 · 0.538 | 0.496 · 0.948 | 0.500 · 0.364 | 0.465 · 0.678 |
| **six-head CNN, SGD, MGDA-LGN** | 0.494 · 0.506 | 0.535 · 0.943 | 0.534 · 0.455 | 0.528 · 0.673 |
| **six-head CNN, SGD, SVD-PGA** | 0.498 · 0.544 | 0.547 · 0.958 | 0.535 · 0.467 | 0.514 · 0.697 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.490 · 0.548 | 0.549 · 0.944 | 0.510 · 0.408 | 0.486 · 0.664 |
| **six-head CNN, SGD, UPGrad** | 0.485 · 0.515 | 0.498 · 0.966 | 0.517 · 0.391 | 0.472 · 0.656 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.582 [0.567, 0.597] | 0.624 [0.607, 0.649] | 0.641 [0.627, 0.656] | 0.582 · 0.693 | 0.578 · 0.614 | 0.577 · 0.803 | 0.555 · 0.540 | 0.649 · 0.615 |
| **six-head CNN, SGD, MGDA** | 0.599 [0.580, 0.618] | 0.632 [0.612, 0.659] | 0.627 [0.608, 0.644] | 0.625 · 0.731 | 0.578 · 0.630 | 0.665 · 0.768 | 0.519 · 0.506 | 0.598 · 0.576 |
| **six-head CNN, SGD, MGDA-GN** | 0.598 [0.583, 0.613] | 0.645 [0.627, 0.666] | 0.649 [0.636, 0.662] | 0.597 · 0.723 | 0.571 · 0.630 | 0.650 · 0.778 | 0.546 · 0.536 | 0.636 · 0.617 |
| **six-head CNN, SGD, MGDA-LN** | 0.576 [0.559, 0.593] | 0.620 [0.599, 0.648] | 0.611 [0.594, 0.629] | 0.525 · 0.676 | 0.596 · 0.654 | 0.641 · 0.758 | 0.548 · 0.528 | 0.627 · 0.620 |
| **six-head CNN, SGD, MGDA-LGN** | 0.619 [0.604, 0.634] | 0.641 [0.623, 0.663] | 0.654 [0.641, 0.667] | 0.608 · 0.703 | 0.578 · 0.662 | 0.747 · 0.781 | 0.561 · 0.536 | 0.612 · 0.569 |
| **six-head CNN, SGD, SVD-PGA** | 0.606 [0.591, 0.622] | 0.654 [0.638, 0.674] | 0.655 [0.639, 0.671] | 0.586 · 0.719 | 0.576 · 0.637 | 0.681 · 0.771 | 0.540 · 0.548 | 0.642 · 0.621 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.575 [0.559, 0.591] | 0.618 [0.600, 0.642] | 0.618 [0.598, 0.637] | 0.588 · 0.725 | 0.584 · 0.606 | 0.573 · 0.719 | 0.518 · 0.534 | 0.617 · 0.560 |
| **six-head CNN, SGD, UPGrad** | 0.575 [0.558, 0.593] | 0.624 [0.606, 0.649] | 0.633 [0.617, 0.649] | 0.591 · 0.698 | 0.580 · 0.593 | 0.539 · 0.763 | 0.561 · 0.552 | 0.637 · 0.617 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.489 · 0.544 | 0.508 · 0.413 | 0.468 · 0.653 |
| **six-head CNN, SGD, MGDA** | 0.521 · 0.556 | 0.524 · 0.381 | 0.500 · 0.687 |
| **six-head CNN, SGD, MGDA-GN** | 0.493 · 0.537 | 0.505 · 0.418 | 0.513 · 0.683 |
| **six-head CNN, SGD, MGDA-LN** | 0.482 · 0.538 | 0.500 · 0.364 | 0.465 · 0.678 |
| **six-head CNN, SGD, MGDA-LGN** | 0.494 · 0.506 | 0.534 · 0.455 | 0.528 · 0.673 |
| **six-head CNN, SGD, SVD-PGA** | 0.498 · 0.544 | 0.535 · 0.467 | 0.514 · 0.697 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.490 · 0.548 | 0.510 · 0.408 | 0.486 · 0.664 |
| **six-head CNN, SGD, UPGrad** | 0.485 · 0.515 | 0.517 · 0.391 | 0.472 · 0.656 |
