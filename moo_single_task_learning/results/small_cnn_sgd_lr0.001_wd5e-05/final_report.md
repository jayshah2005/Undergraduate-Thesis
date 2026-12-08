# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.001_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 2, 4, 5; seeds 0–4 on folds 1, 3
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.883 [0.869, 0.897] | 0.957 [0.950, 0.964] | 0.981 [0.978, 0.984] | 0.585 · 0.625 | 0.960 · 0.991 | 0.995 · 1.000 | 0.960 · 0.990 | 0.915 · 0.999 |
| **six-head CNN, SGD, MGDA** | 0.866 [0.851, 0.879] | 0.941 [0.932, 0.949] | 0.975 [0.970, 0.979] | 0.555 · 0.620 | 0.920 · 0.994 | 0.995 · 0.999 | 0.945 · 0.966 | 0.915 · 0.991 |
| **six-head CNN, SGD, MGDA-GN** | 0.889 [0.873, 0.904] | 0.959 [0.952, 0.966] | 0.983 [0.979, 0.986] | 0.645 · 0.686 | 0.970 · 0.996 | 0.995 · 0.999 | 0.920 · 0.978 | 0.915 · 0.993 |
| **six-head CNN, SGD, MGDA-LN** | 0.852 [0.835, 0.868] | 0.910 [0.894, 0.927] | 0.962 [0.955, 0.968] | 0.660 · 0.659 | 0.915 · 0.971 | 0.965 · 0.997 | 0.955 · 0.992 | 0.765 · 0.836 |
| **six-head CNN, SGD, MGDA-LGN** | 0.891 [0.876, 0.905] | 0.957 [0.949, 0.965] | 0.982 [0.978, 0.985] | 0.625 · 0.659 | 0.940 · 0.996 | 0.995 · 1.000 | 0.935 · 0.976 | 0.960 · 0.981 |
| **six-head CNN, SGD, SVD-PGA** | 0.883 [0.867, 0.898] | 0.939 [0.929, 0.948] | 0.974 [0.969, 0.978] | 0.645 · 0.688 | 0.960 · 0.995 | 0.995 · 0.998 | 0.945 · 0.980 | 0.870 · 0.988 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.868 [0.853, 0.882] | 0.938 [0.928, 0.948] | 0.974 [0.969, 0.978] | 0.580 · 0.659 | 0.975 · 0.999 | 0.995 · 0.999 | 0.925 · 0.971 | 0.865 · 0.985 |
| **six-head CNN, SGD, UPGrad** | 0.881 [0.866, 0.895] | 0.948 [0.939, 0.956] | 0.977 [0.973, 0.981] | 0.590 · 0.672 | 0.980 · 0.998 | 0.990 · 1.000 | 0.945 · 0.971 | 0.900 · 0.977 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.616 [0.606, 0.624] | 0.505 [0.480, 0.535] | 0.690 [0.678, 0.701] | 0.684 · 0.560 | 0.701 · 0.622 | 0.495 · 0.454 | 0.550 · 0.323 | 0.690 · 0.486 |
| **six-head CNN, SGD, MGDA** | 0.552 [0.534, 0.569] | 0.359 [0.347, 0.376] | 0.582 [0.565, 0.599] | 0.472 · 0.345 | 0.564 · 0.520 | 0.587 · 0.524 | 0.532 · 0.229 | 0.579 · 0.425 |
| **six-head CNN, SGD, MGDA-GN** | 0.642 [0.622, 0.661] | 0.428 [0.404, 0.461] | 0.643 [0.624, 0.661] | 0.583 · 0.533 | 0.670 · 0.579 | 0.686 · 0.562 | 0.532 · 0.283 | 0.708 · 0.424 |
| **six-head CNN, SGD, MGDA-LN** | 0.645 [0.627, 0.663] | 0.472 [0.443, 0.507] | 0.669 [0.651, 0.686] | 0.681 · 0.558 | 0.701 · 0.623 | 0.604 · 0.505 | 0.511 · 0.202 | 0.702 · 0.417 |
| **six-head CNN, SGD, MGDA-LGN** | 0.632 [0.614, 0.649] | 0.402 [0.382, 0.430] | 0.623 [0.602, 0.644] | 0.497 · 0.437 | 0.662 · 0.588 | 0.697 · 0.537 | 0.533 · 0.223 | 0.691 · 0.449 |
| **six-head CNN, SGD, SVD-PGA** | 0.605 [0.587, 0.624] | 0.386 [0.369, 0.413] | 0.608 [0.589, 0.627] | 0.476 · 0.353 | 0.574 · 0.600 | 0.707 · 0.555 | 0.522 · 0.242 | 0.718 · 0.395 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.630 [0.618, 0.644] | 0.423 [0.402, 0.456] | 0.646 [0.628, 0.663] | 0.658 · 0.529 | 0.577 · 0.585 | 0.713 · 0.569 | 0.507 · 0.274 | 0.723 · 0.438 |
| **six-head CNN, SGD, UPGrad** | 0.638 [0.622, 0.655] | 0.494 [0.469, 0.525] | 0.685 [0.671, 0.699] | 0.619 · 0.565 | 0.701 · 0.577 | 0.540 · 0.402 | 0.555 · 0.280 | 0.708 · 0.457 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.500 · 0.541 | 0.442 · 0.533 | 0.500 · 0.129 |
| **six-head CNN, SGD, MGDA** | 0.503 · 0.380 | 0.434 · 0.431 | 0.539 · 0.163 |
| **six-head CNN, SGD, MGDA-GN** | 0.504 · 0.387 | 0.506 · 0.477 | 0.524 · 0.152 |
| **six-head CNN, SGD, MGDA-LN** | 0.520 · 0.441 | 0.492 · 0.515 | 0.484 · 0.099 |
| **six-head CNN, SGD, MGDA-LGN** | 0.501 · 0.391 | 0.500 · 0.447 | 0.548 · 0.150 |
| **six-head CNN, SGD, SVD-PGA** | 0.511 · 0.370 | 0.468 · 0.448 | 0.533 · 0.110 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.514 · 0.367 | 0.457 · 0.456 | 0.500 · 0.155 |
| **six-head CNN, SGD, UPGrad** | 0.521 · 0.516 | 0.493 · 0.528 | 0.524 · 0.118 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.657 [0.647, 0.665] | 0.448 [0.424, 0.481] | 0.739 [0.728, 0.749] | 0.772 · 0.554 | 0.787 · 0.619 | 0.496 · 0.448 | 0.639 · 0.319 | 0.628 · 0.312 |
| **six-head CNN, SGD, MGDA** | 0.596 [0.579, 0.615] | 0.322 [0.310, 0.338] | 0.661 [0.648, 0.675] | 0.508 · 0.279 | 0.615 · 0.502 | 0.607 · 0.519 | 0.605 · 0.220 | 0.623 · 0.421 |
| **six-head CNN, SGD, MGDA-GN** | 0.719 [0.700, 0.737] | 0.415 [0.392, 0.447] | 0.733 [0.720, 0.746] | 0.644 · 0.477 | 0.760 · 0.565 | 0.760 · 0.555 | 0.605 · 0.271 | 0.795 · 0.420 |
| **six-head CNN, SGD, MGDA-LN** | 0.721 [0.703, 0.737] | 0.462 [0.435, 0.498] | 0.755 [0.742, 0.767] | 0.768 · 0.548 | 0.791 · 0.610 | 0.641 · 0.498 | 0.591 · 0.190 | 0.783 · 0.411 |
| **six-head CNN, SGD, MGDA-LGN** | 0.713 [0.694, 0.731] | 0.380 [0.360, 0.410] | 0.708 [0.692, 0.725] | 0.611 · 0.384 | 0.737 · 0.565 | 0.767 · 0.528 | 0.612 · 0.208 | 0.768 · 0.445 |
| **six-head CNN, SGD, SVD-PGA** | 0.679 [0.661, 0.697] | 0.364 [0.346, 0.391] | 0.698 [0.682, 0.713] | 0.562 · 0.297 | 0.632 · 0.582 | 0.783 · 0.548 | 0.593 · 0.227 | 0.801 · 0.391 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.703 [0.689, 0.715] | 0.413 [0.391, 0.444] | 0.737 [0.724, 0.749] | 0.722 · 0.511 | 0.626 · 0.569 | 0.786 · 0.563 | 0.588 · 0.263 | 0.804 · 0.434 |
| **six-head CNN, SGD, UPGrad** | 0.716 [0.702, 0.732] | 0.483 [0.458, 0.512] | 0.760 [0.749, 0.770] | 0.737 · 0.559 | 0.791 · 0.562 | 0.597 · 0.395 | 0.611 · 0.262 | 0.795 · 0.455 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.500 · 0.541 | 0.404 · 0.006 | 0.442 · 0.533 | 0.500 · 0.129 |
| **six-head CNN, SGD, MGDA** | 0.503 · 0.380 | 0.422 · 0.005 | 0.434 · 0.431 | 0.539 · 0.163 |
| **six-head CNN, SGD, MGDA-GN** | 0.504 · 0.387 | 0.482 · 0.006 | 0.506 · 0.477 | 0.524 · 0.152 |
| **six-head CNN, SGD, MGDA-LN** | 0.520 · 0.441 | 0.496 · 0.007 | 0.492 · 0.515 | 0.484 · 0.099 |
| **six-head CNN, SGD, MGDA-LGN** | 0.501 · 0.391 | 0.460 · 0.005 | 0.500 · 0.447 | 0.548 · 0.150 |
| **six-head CNN, SGD, SVD-PGA** | 0.511 · 0.370 | 0.458 · 0.005 | 0.468 · 0.448 | 0.533 · 0.110 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.514 · 0.367 | 0.486 · 0.005 | 0.457 · 0.456 | 0.500 · 0.155 |
| **six-head CNN, SGD, UPGrad** | 0.521 · 0.516 | 0.494 · 0.005 | 0.493 · 0.528 | 0.524 · 0.118 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.703 [0.692, 0.713] | 0.850 [0.843, 0.857] | 0.760 [0.751, 0.769] | 0.663 · 0.822 | 0.676 · 0.866 | 0.760 · 0.908 | 0.683 · 0.776 | 0.731 · 0.874 |
| **six-head CNN, SGD, MGDA** | 0.696 [0.683, 0.709] | 0.838 [0.829, 0.847] | 0.754 [0.743, 0.765] | 0.682 · 0.835 | 0.681 · 0.834 | 0.738 · 0.908 | 0.667 · 0.799 | 0.720 · 0.857 |
| **six-head CNN, SGD, MGDA-GN** | 0.689 [0.678, 0.701] | 0.848 [0.842, 0.854] | 0.758 [0.750, 0.767] | 0.618 · 0.862 | 0.683 · 0.861 | 0.772 · 0.904 | 0.677 · 0.798 | 0.735 · 0.886 |
| **six-head CNN, SGD, MGDA-LN** | 0.697 [0.687, 0.707] | 0.838 [0.828, 0.848] | 0.760 [0.750, 0.769] | 0.674 · 0.858 | 0.681 · 0.844 | 0.759 · 0.907 | 0.673 · 0.796 | 0.712 · 0.874 |
| **six-head CNN, SGD, MGDA-LGN** | 0.694 [0.679, 0.708] | 0.846 [0.837, 0.856] | 0.766 [0.754, 0.777] | 0.650 · 0.823 | 0.673 · 0.863 | 0.744 · 0.905 | 0.671 · 0.791 | 0.721 · 0.889 |
| **six-head CNN, SGD, SVD-PGA** | 0.661 [0.648, 0.675] | 0.838 [0.831, 0.845] | 0.747 [0.738, 0.757] | 0.620 · 0.868 | 0.637 · 0.850 | 0.773 · 0.909 | 0.662 · 0.803 | 0.672 · 0.880 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.692 [0.680, 0.704] | 0.845 [0.839, 0.852] | 0.758 [0.749, 0.767] | 0.675 · 0.852 | 0.684 · 0.854 | 0.773 · 0.909 | 0.660 · 0.800 | 0.687 · 0.885 |
| **six-head CNN, SGD, UPGrad** | 0.691 [0.678, 0.703] | 0.841 [0.834, 0.848] | 0.749 [0.739, 0.758] | 0.677 · 0.831 | 0.684 · 0.874 | 0.725 · 0.901 | 0.675 · 0.780 | 0.708 · 0.872 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.496 · 0.551 | 0.498 · 0.952 | 0.500 · 0.383 | 0.510 · 0.687 |
| **six-head CNN, SGD, MGDA** | 0.495 · 0.542 | 0.496 · 0.962 | 0.530 · 0.469 | 0.501 · 0.685 |
| **six-head CNN, SGD, MGDA-GN** | 0.493 · 0.563 | 0.590 · 0.966 | 0.506 · 0.473 | 0.481 · 0.685 |
| **six-head CNN, SGD, MGDA-LN** | 0.479 · 0.549 | 0.496 · 0.954 | 0.519 · 0.461 | 0.504 · 0.663 |
| **six-head CNN, SGD, MGDA-LGN** | 0.485 · 0.559 | 0.492 · 0.950 | 0.527 · 0.466 | 0.528 · 0.714 |
| **six-head CNN, SGD, SVD-PGA** | 0.453 · 0.524 | 0.586 · 0.963 | 0.511 · 0.459 | 0.465 · 0.679 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.472 · 0.537 | 0.547 · 0.962 | 0.536 · 0.487 | 0.501 · 0.680 |
| **six-head CNN, SGD, UPGrad** | 0.478 · 0.508 | 0.500 · 0.949 | 0.517 · 0.399 | 0.488 · 0.685 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.598 [0.585, 0.610] | 0.645 [0.629, 0.664] | 0.645 [0.632, 0.659] | 0.576 · 0.711 | 0.565 · 0.661 | 0.667 · 0.780 | 0.567 · 0.534 | 0.613 · 0.587 |
| **six-head CNN, SGD, MGDA** | 0.601 [0.585, 0.617] | 0.647 [0.628, 0.669] | 0.654 [0.639, 0.669] | 0.609 · 0.727 | 0.577 · 0.604 | 0.640 · 0.791 | 0.555 · 0.587 | 0.640 · 0.667 |
| **six-head CNN, SGD, MGDA-GN** | 0.586 [0.573, 0.599] | 0.649 [0.632, 0.672] | 0.658 [0.646, 0.670] | 0.512 · 0.719 | 0.571 · 0.646 | 0.691 · 0.777 | 0.568 · 0.582 | 0.642 · 0.640 |
| **six-head CNN, SGD, MGDA-LN** | 0.605 [0.593, 0.616] | 0.641 [0.621, 0.664] | 0.662 [0.647, 0.676] | 0.597 · 0.711 | 0.577 · 0.633 | 0.682 · 0.777 | 0.569 · 0.559 | 0.618 · 0.649 |
| **six-head CNN, SGD, MGDA-LGN** | 0.592 [0.575, 0.609] | 0.661 [0.643, 0.684] | 0.663 [0.646, 0.680] | 0.572 · 0.731 | 0.577 · 0.625 | 0.637 · 0.764 | 0.522 · 0.586 | 0.643 · 0.644 |
| **six-head CNN, SGD, SVD-PGA** | 0.572 [0.554, 0.587] | 0.638 [0.624, 0.657] | 0.647 [0.633, 0.659] | 0.516 · 0.724 | 0.575 · 0.639 | 0.696 · 0.791 | 0.555 · 0.578 | 0.597 · 0.652 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.603 [0.588, 0.617] | 0.647 [0.631, 0.665] | 0.656 [0.643, 0.669] | 0.604 · 0.713 | 0.583 · 0.649 | 0.696 · 0.792 | 0.548 · 0.571 | 0.606 · 0.642 |
| **six-head CNN, SGD, UPGrad** | 0.588 [0.572, 0.605] | 0.637 [0.618, 0.657] | 0.632 [0.617, 0.648] | 0.592 · 0.724 | 0.578 · 0.644 | 0.611 · 0.749 | 0.561 · 0.537 | 0.621 · 0.598 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.496 · 0.551 | 0.500 · 0.383 | 0.510 · 0.687 |
| **six-head CNN, SGD, MGDA** | 0.495 · 0.542 | 0.530 · 0.469 | 0.501 · 0.685 |
| **six-head CNN, SGD, MGDA-GN** | 0.493 · 0.563 | 0.506 · 0.473 | 0.481 · 0.685 |
| **six-head CNN, SGD, MGDA-LN** | 0.479 · 0.549 | 0.519 · 0.461 | 0.504 · 0.663 |
| **six-head CNN, SGD, MGDA-LGN** | 0.485 · 0.559 | 0.527 · 0.466 | 0.528 · 0.714 |
| **six-head CNN, SGD, SVD-PGA** | 0.453 · 0.524 | 0.511 · 0.459 | 0.465 · 0.679 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.472 · 0.537 | 0.536 · 0.487 | 0.501 · 0.680 |
| **six-head CNN, SGD, UPGrad** | 0.478 · 0.508 | 0.517 · 0.399 | 0.488 · 0.685 |
