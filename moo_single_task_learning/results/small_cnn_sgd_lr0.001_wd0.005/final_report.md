# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.001_wd0.005`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.888 [0.874, 0.902] | 0.940 [0.932, 0.949] | 0.971 [0.967, 0.975] | 0.640 · 0.634 | 0.975 · 0.997 | 0.995 · 1.000 | 0.915 · 0.971 | 0.915 · 0.992 |
| **six-head CNN, SGD, MGDA** | 0.877 [0.864, 0.890] | 0.936 [0.925, 0.945] | 0.973 [0.968, 0.977] | 0.560 · 0.620 | 0.900 · 0.992 | 0.985 · 0.999 | 0.950 · 0.974 | 0.990 · 0.999 |
| **six-head CNN, SGD, MGDA-GN** | 0.889 [0.873, 0.904] | 0.959 [0.951, 0.965] | 0.982 [0.978, 0.985] | 0.650 · 0.685 | 0.945 · 0.996 | 0.990 · 0.999 | 0.935 · 0.975 | 0.925 · 0.997 |
| **six-head CNN, SGD, MGDA-LN** | 0.873 [0.857, 0.888] | 0.932 [0.918, 0.944] | 0.969 [0.963, 0.974] | 0.660 · 0.713 | 0.890 · 0.985 | 0.990 · 1.000 | 0.980 · 0.988 | 0.845 · 0.879 |
| **six-head CNN, SGD, MGDA-LGN** | 0.886 [0.870, 0.900] | 0.953 [0.945, 0.960] | 0.979 [0.974, 0.983] | 0.625 · 0.659 | 0.900 · 0.972 | 0.995 · 1.000 | 0.960 · 0.992 | 0.950 · 0.982 |
| **six-head CNN, SGD, SVD-PGA** | 0.860 [0.842, 0.877] | 0.925 [0.913, 0.936] | 0.966 [0.960, 0.972] | 0.635 · 0.681 | 0.895 · 0.976 | 0.990 · 0.999 | 0.915 · 0.971 | 0.865 · 0.976 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.870 [0.853, 0.886] | 0.925 [0.915, 0.936] | 0.967 [0.961, 0.972] | 0.635 · 0.675 | 0.940 · 0.992 | 0.990 · 0.999 | 0.920 · 0.968 | 0.865 · 0.976 |
| **six-head CNN, SGD, UPGrad** | 0.883 [0.869, 0.898] | 0.968 [0.962, 0.973] | 0.986 [0.984, 0.989] | 0.540 · 0.640 | 0.955 · 1.000 | 0.985 · 0.999 | 0.965 · 0.998 | 0.970 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.631 [0.611, 0.651] | 0.494 [0.469, 0.526] | 0.676 [0.659, 0.692] | 0.666 · 0.576 | 0.701 · 0.637 | 0.538 · 0.485 | 0.551 · 0.198 | 0.694 · 0.447 |
| **six-head CNN, SGD, MGDA** | 0.585 [0.564, 0.606] | 0.361 [0.350, 0.378] | 0.587 [0.570, 0.603] | 0.482 · 0.346 | 0.597 · 0.544 | 0.599 · 0.531 | 0.522 · 0.222 | 0.695 · 0.442 |
| **six-head CNN, SGD, MGDA-GN** | 0.638 [0.617, 0.658] | 0.428 [0.407, 0.460] | 0.645 [0.627, 0.662] | 0.592 · 0.537 | 0.670 · 0.586 | 0.659 · 0.558 | 0.528 · 0.291 | 0.718 · 0.424 |
| **six-head CNN, SGD, MGDA-LN** | 0.614 [0.595, 0.633] | 0.477 [0.450, 0.509] | 0.655 [0.637, 0.672] | 0.531 · 0.525 | 0.686 · 0.655 | 0.613 · 0.514 | 0.533 · 0.231 | 0.695 · 0.475 |
| **six-head CNN, SGD, MGDA-LGN** | 0.644 [0.629, 0.659] | 0.424 [0.406, 0.448] | 0.636 [0.619, 0.653] | 0.488 · 0.463 | 0.701 · 0.575 | 0.677 · 0.476 | 0.540 · 0.213 | 0.718 · 0.437 |
| **six-head CNN, SGD, SVD-PGA** | 0.604 [0.587, 0.620] | 0.405 [0.385, 0.436] | 0.622 [0.602, 0.642] | 0.546 · 0.455 | 0.569 · 0.564 | 0.704 · 0.539 | 0.526 · 0.294 | 0.713 · 0.399 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.619 [0.600, 0.638] | 0.425 [0.405, 0.455] | 0.645 [0.628, 0.661] | 0.601 · 0.548 | 0.585 · 0.582 | 0.713 · 0.561 | 0.519 · 0.275 | 0.718 · 0.422 |
| **six-head CNN, SGD, UPGrad** | 0.619 [0.604, 0.634] | 0.473 [0.452, 0.503] | 0.661 [0.646, 0.676] | 0.602 · 0.530 | 0.699 · 0.598 | 0.528 · 0.408 | 0.529 · 0.245 | 0.704 · 0.437 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.514 · 0.388 | 0.463 · 0.557 | 0.500 · 0.126 |
| **six-head CNN, SGD, MGDA** | 0.509 · 0.376 | 0.456 · 0.447 | 0.539 · 0.167 |
| **six-head CNN, SGD, MGDA-GN** | 0.511 · 0.391 | 0.490 · 0.477 | 0.512 · 0.147 |
| **six-head CNN, SGD, MGDA-LN** | 0.518 · 0.524 | 0.450 · 0.534 | 0.511 · 0.124 |
| **six-head CNN, SGD, MGDA-LGN** | 0.511 · 0.459 | 0.524 · 0.464 | 0.543 · 0.144 |
| **six-head CNN, SGD, SVD-PGA** | 0.502 · 0.392 | 0.436 · 0.430 | 0.513 · 0.149 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.506 · 0.387 | 0.478 · 0.462 | 0.518 · 0.157 |
| **six-head CNN, SGD, UPGrad** | 0.510 · 0.457 | 0.446 · 0.518 | 0.501 · 0.116 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.673 [0.654, 0.692] | 0.465 [0.439, 0.499] | 0.738 [0.723, 0.753] | 0.752 · 0.569 | 0.791 · 0.630 | 0.566 · 0.476 | 0.630 · 0.185 | 0.629 · 0.373 |
| **six-head CNN, SGD, MGDA** | 0.640 [0.621, 0.660] | 0.326 [0.315, 0.343] | 0.669 [0.656, 0.683] | 0.513 · 0.277 | 0.668 · 0.533 | 0.621 · 0.525 | 0.593 · 0.214 | 0.778 · 0.438 |
| **six-head CNN, SGD, MGDA-GN** | 0.714 [0.695, 0.733] | 0.415 [0.393, 0.445] | 0.733 [0.720, 0.745] | 0.651 · 0.480 | 0.760 · 0.571 | 0.733 · 0.549 | 0.603 · 0.279 | 0.801 · 0.420 |
| **six-head CNN, SGD, MGDA-LN** | 0.693 [0.674, 0.711] | 0.463 [0.435, 0.497] | 0.739 [0.725, 0.752] | 0.632 · 0.503 | 0.764 · 0.640 | 0.650 · 0.508 | 0.627 · 0.218 | 0.778 · 0.471 |
| **six-head CNN, SGD, MGDA-LGN** | 0.720 [0.705, 0.734] | 0.404 [0.386, 0.430] | 0.720 [0.706, 0.733] | 0.560 · 0.414 | 0.791 · 0.561 | 0.751 · 0.469 | 0.611 · 0.199 | 0.801 · 0.434 |
| **six-head CNN, SGD, SVD-PGA** | 0.683 [0.667, 0.699] | 0.391 [0.370, 0.420] | 0.716 [0.700, 0.732] | 0.641 · 0.418 | 0.619 · 0.541 | 0.777 · 0.533 | 0.612 · 0.283 | 0.798 · 0.396 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.689 [0.672, 0.706] | 0.412 [0.392, 0.441] | 0.734 [0.720, 0.747] | 0.654 · 0.492 | 0.634 · 0.565 | 0.786 · 0.554 | 0.597 · 0.263 | 0.801 · 0.418 |
| **six-head CNN, SGD, UPGrad** | 0.694 [0.680, 0.707] | 0.456 [0.434, 0.486] | 0.737 [0.724, 0.750] | 0.675 · 0.502 | 0.779 · 0.585 | 0.583 · 0.400 | 0.609 · 0.234 | 0.791 · 0.433 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.514 · 0.388 | 0.412 · 0.004 | 0.463 · 0.557 | 0.500 · 0.126 |
| **six-head CNN, SGD, MGDA** | 0.509 · 0.376 | 0.418 · 0.006 | 0.456 · 0.447 | 0.539 · 0.167 |
| **six-head CNN, SGD, MGDA-GN** | 0.511 · 0.391 | 0.484 · 0.005 | 0.490 · 0.477 | 0.512 · 0.147 |
| **six-head CNN, SGD, MGDA-LN** | 0.518 · 0.524 | 0.462 · 0.008 | 0.450 · 0.534 | 0.511 · 0.124 |
| **six-head CNN, SGD, MGDA-LGN** | 0.511 · 0.459 | 0.442 · 0.005 | 0.524 · 0.464 | 0.543 · 0.144 |
| **six-head CNN, SGD, SVD-PGA** | 0.502 · 0.392 | 0.482 · 0.006 | 0.436 · 0.430 | 0.513 · 0.149 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.506 · 0.387 | 0.484 · 0.005 | 0.478 · 0.462 | 0.518 · 0.157 |
| **six-head CNN, SGD, UPGrad** | 0.510 · 0.457 | 0.466 · 0.005 | 0.446 · 0.518 | 0.501 · 0.116 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.692 [0.681, 0.703] | 0.850 [0.843, 0.856] | 0.760 [0.751, 0.769] | 0.643 · 0.844 | 0.687 · 0.874 | 0.776 · 0.916 | 0.667 · 0.781 | 0.696 · 0.870 |
| **six-head CNN, SGD, MGDA** | 0.694 [0.681, 0.707] | 0.840 [0.832, 0.848] | 0.751 [0.740, 0.761] | 0.679 · 0.835 | 0.668 · 0.827 | 0.738 · 0.907 | 0.667 · 0.786 | 0.722 · 0.866 |
| **six-head CNN, SGD, MGDA-GN** | 0.684 [0.673, 0.695] | 0.846 [0.840, 0.852] | 0.754 [0.745, 0.764] | 0.615 · 0.863 | 0.687 · 0.858 | 0.772 · 0.907 | 0.658 · 0.802 | 0.729 · 0.882 |
| **six-head CNN, SGD, MGDA-LN** | 0.682 [0.666, 0.697] | 0.837 [0.827, 0.848] | 0.751 [0.737, 0.764] | 0.632 · 0.844 | 0.684 · 0.849 | 0.759 · 0.908 | 0.673 · 0.784 | 0.673 · 0.849 |
| **six-head CNN, SGD, MGDA-LGN** | 0.699 [0.687, 0.712] | 0.855 [0.846, 0.864] | 0.770 [0.760, 0.780] | 0.650 · 0.822 | 0.683 · 0.865 | 0.768 · 0.910 | 0.675 · 0.797 | 0.721 · 0.889 |
| **six-head CNN, SGD, SVD-PGA** | 0.700 [0.689, 0.711] | 0.848 [0.839, 0.856] | 0.759 [0.749, 0.770] | 0.675 · 0.822 | 0.676 · 0.851 | 0.765 · 0.902 | 0.673 · 0.795 | 0.722 · 0.886 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.702 [0.691, 0.713] | 0.850 [0.842, 0.858] | 0.762 [0.753, 0.771] | 0.670 · 0.813 | 0.681 · 0.858 | 0.768 · 0.906 | 0.662 · 0.797 | 0.737 · 0.885 |
| **six-head CNN, SGD, UPGrad** | 0.672 [0.661, 0.682] | 0.843 [0.834, 0.852] | 0.754 [0.744, 0.763] | 0.663 · 0.815 | 0.684 · 0.866 | 0.686 · 0.888 | 0.662 · 0.802 | 0.695 · 0.840 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.469 · 0.521 | 0.494 · 0.960 | 0.519 · 0.412 | 0.513 · 0.686 |
| **six-head CNN, SGD, MGDA** | 0.491 · 0.578 | 0.543 · 0.965 | 0.512 · 0.432 | 0.513 · 0.661 |
| **six-head CNN, SGD, MGDA-GN** | 0.493 · 0.563 | 0.586 · 0.971 | 0.517 · 0.493 | 0.459 · 0.683 |
| **six-head CNN, SGD, MGDA-LN** | 0.481 · 0.553 | 0.492 · 0.948 | 0.512 · 0.396 | 0.493 · 0.686 |
| **six-head CNN, SGD, MGDA-LGN** | 0.485 · 0.563 | 0.551 · 0.964 | 0.524 · 0.471 | 0.516 · 0.704 |
| **six-head CNN, SGD, SVD-PGA** | 0.484 · 0.557 | 0.549 · 0.967 | 0.522 · 0.449 | 0.509 · 0.688 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.502 · 0.566 | 0.498 · 0.970 | 0.525 · 0.466 | 0.502 · 0.697 |
| **six-head CNN, SGD, UPGrad** | 0.480 · 0.554 | 0.488 · 0.964 | 0.514 · 0.469 | 0.442 · 0.709 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.603 [0.591, 0.615] | 0.644 [0.630, 0.663] | 0.647 [0.634, 0.661] | 0.567 · 0.710 | 0.591 · 0.674 | 0.697 · 0.796 | 0.562 · 0.522 | 0.609 · 0.574 |
| **six-head CNN, SGD, MGDA** | 0.595 [0.580, 0.610] | 0.636 [0.621, 0.658] | 0.650 [0.636, 0.663] | 0.604 · 0.728 | 0.571 · 0.632 | 0.640 · 0.785 | 0.540 · 0.545 | 0.620 · 0.572 |
| **six-head CNN, SGD, MGDA-GN** | 0.583 [0.570, 0.596] | 0.648 [0.635, 0.664] | 0.655 [0.643, 0.668] | 0.507 · 0.719 | 0.590 · 0.668 | 0.691 · 0.785 | 0.549 · 0.603 | 0.636 · 0.626 |
| **six-head CNN, SGD, MGDA-LN** | 0.575 [0.556, 0.594] | 0.632 [0.610, 0.661] | 0.640 [0.619, 0.660] | 0.538 · 0.705 | 0.578 · 0.634 | 0.682 · 0.780 | 0.554 · 0.566 | 0.539 · 0.527 |
| **six-head CNN, SGD, MGDA-LGN** | 0.605 [0.591, 0.620] | 0.659 [0.640, 0.685] | 0.665 [0.652, 0.678] | 0.572 · 0.728 | 0.578 · 0.638 | 0.680 · 0.770 | 0.561 · 0.580 | 0.643 · 0.638 |
| **six-head CNN, SGD, SVD-PGA** | 0.606 [0.593, 0.618] | 0.650 [0.631, 0.675] | 0.657 [0.643, 0.671] | 0.598 · 0.729 | 0.571 · 0.609 | 0.679 · 0.772 | 0.561 · 0.595 | 0.632 · 0.654 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.610 [0.597, 0.624] | 0.655 [0.638, 0.679] | 0.661 [0.648, 0.674] | 0.589 · 0.732 | 0.583 · 0.643 | 0.685 · 0.784 | 0.548 · 0.569 | 0.663 · 0.645 |
| **six-head CNN, SGD, UPGrad** | 0.570 [0.557, 0.581] | 0.650 [0.634, 0.668] | 0.649 [0.636, 0.661] | 0.597 · 0.726 | 0.578 · 0.601 | 0.524 · 0.708 | 0.555 · 0.590 | 0.640 · 0.676 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.469 · 0.521 | 0.519 · 0.412 | 0.513 · 0.686 |
| **six-head CNN, SGD, MGDA** | 0.491 · 0.578 | 0.512 · 0.432 | 0.513 · 0.661 |
| **six-head CNN, SGD, MGDA-GN** | 0.493 · 0.563 | 0.517 · 0.493 | 0.459 · 0.683 |
| **six-head CNN, SGD, MGDA-LN** | 0.481 · 0.553 | 0.512 · 0.396 | 0.493 · 0.686 |
| **six-head CNN, SGD, MGDA-LGN** | 0.485 · 0.563 | 0.524 · 0.471 | 0.516 · 0.704 |
| **six-head CNN, SGD, SVD-PGA** | 0.484 · 0.557 | 0.522 · 0.449 | 0.509 · 0.688 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.502 · 0.566 | 0.525 · 0.466 | 0.502 · 0.697 |
| **six-head CNN, SGD, UPGrad** | 0.480 · 0.554 | 0.514 · 0.469 | 0.442 · 0.709 |
