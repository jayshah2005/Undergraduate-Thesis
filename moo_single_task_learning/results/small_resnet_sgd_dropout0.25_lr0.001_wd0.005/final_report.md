# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 0.005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001_wd0.005`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.903 [0.891, 0.915] | 0.951 [0.940, 0.962] | 0.974 [0.968, 0.979] | 0.575 · 0.619 | 0.985 · 0.991 | 0.985 · 0.999 | 0.980 · 0.976 | 0.990 · 0.996 |
| **six-head small ResNet, SGD, MGDA** | 0.861 [0.845, 0.875] | 0.924 [0.910, 0.937] | 0.970 [0.964, 0.974] | 0.550 · 0.640 | 0.910 · 0.972 | 0.980 · 0.981 | 0.905 · 0.948 | 0.960 · 0.995 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.860 [0.845, 0.874] | 0.936 [0.927, 0.945] | 0.972 [0.968, 0.976] | 0.565 · 0.616 | 0.955 · 0.997 | 0.980 · 0.998 | 0.910 · 0.988 | 0.890 · 0.992 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.860 [0.844, 0.875] | 0.936 [0.925, 0.945] | 0.972 [0.966, 0.977] | 0.590 · 0.635 | 0.910 · 0.974 | 0.990 · 0.999 | 0.865 · 0.938 | 0.945 · 0.994 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.882 [0.867, 0.895] | 0.949 [0.940, 0.957] | 0.978 [0.975, 0.982] | 0.580 · 0.637 | 0.970 · 0.997 | 0.985 · 0.997 | 0.960 · 0.984 | 0.915 · 0.986 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.872 [0.857, 0.886] | 0.925 [0.915, 0.935] | 0.969 [0.965, 0.973] | 0.565 · 0.623 | 0.925 · 0.993 | 0.970 · 0.988 | 0.965 · 0.991 | 0.935 · 0.996 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.877 [0.863, 0.891] | 0.932 [0.922, 0.940] | 0.972 [0.967, 0.975] | 0.565 · 0.618 | 0.945 · 0.995 | 0.970 · 0.992 | 0.950 · 0.992 | 0.955 · 0.997 |
| **six-head small ResNet, SGD, UPGrad** | 0.907 [0.896, 0.917] | 0.962 [0.958, 0.965] | 0.982 [0.980, 0.984] | 0.585 · 0.598 | 0.980 · 0.996 | 0.990 · 0.999 | 0.985 · 0.999 | 0.995 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.625 [0.611, 0.637] | 0.486 [0.464, 0.511] | 0.653 [0.638, 0.666] | 0.591 · 0.560 | 0.693 · 0.644 | 0.495 · 0.435 | 0.535 · 0.211 | 0.708 · 0.430 |
| **six-head small ResNet, SGD, MGDA** | 0.597 [0.575, 0.620] | 0.500 [0.479, 0.525] | 0.671 [0.655, 0.688] | 0.451 · 0.339 | 0.707 · 0.648 | 0.589 · 0.548 | 0.531 · 0.277 | 0.663 · 0.468 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.577 [0.554, 0.599] | 0.385 [0.368, 0.413] | 0.588 [0.568, 0.609] | 0.424 · 0.333 | 0.693 · 0.641 | 0.543 · 0.428 | 0.533 · 0.192 | 0.689 · 0.457 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.659 [0.637, 0.682] | 0.509 [0.489, 0.535] | 0.693 [0.677, 0.708] | 0.658 · 0.544 | 0.667 · 0.634 | 0.704 · 0.589 | 0.527 · 0.246 | 0.651 · 0.436 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.580 [0.557, 0.604] | 0.449 [0.421, 0.487] | 0.613 [0.591, 0.636] | 0.426 · 0.330 | 0.716 · 0.652 | 0.531 · 0.428 | 0.495 · 0.197 | 0.709 · 0.452 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.594 [0.571, 0.616] | 0.420 [0.391, 0.459] | 0.605 [0.583, 0.629] | 0.438 · 0.333 | 0.707 · 0.607 | 0.559 · 0.435 | 0.526 · 0.193 | 0.710 · 0.456 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.578 [0.555, 0.600] | 0.410 [0.385, 0.448] | 0.599 [0.578, 0.621] | 0.426 · 0.332 | 0.707 · 0.594 | 0.529 · 0.426 | 0.522 · 0.193 | 0.680 · 0.465 |
| **six-head small ResNet, SGD, UPGrad** | 0.603 [0.584, 0.622] | 0.495 [0.467, 0.528] | 0.659 [0.643, 0.674] | 0.619 · 0.581 | 0.709 · 0.605 | 0.498 · 0.413 | 0.463 · 0.194 | 0.685 · 0.483 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.589 · 0.468 | 0.462 · 0.554 | 0.538 · 0.169 |
| **six-head small ResNet, SGD, MGDA** | 0.540 · 0.480 | 0.484 · 0.561 | 0.495 · 0.111 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.442 · 0.407 | 0.471 · 0.431 | 0.499 · 0.108 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.619 · 0.525 | 0.462 · 0.561 | 0.525 · 0.113 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.449 · 0.468 | 0.479 · 0.507 | 0.504 · 0.117 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.459 · 0.410 | 0.506 · 0.494 | 0.499 · 0.109 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.435 · 0.422 | 0.490 · 0.467 | 0.497 · 0.111 |
| **six-head small ResNet, SGD, UPGrad** | 0.516 · 0.461 | 0.435 · 0.579 | 0.497 · 0.106 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.658 [0.646, 0.670] | 0.399 [0.379, 0.430] | 0.694 [0.680, 0.707] | 0.684 · 0.532 | 0.779 · 0.637 | 0.496 · 0.433 | 0.577 · 0.206 | 0.676 · 0.258 |
| **six-head small ResNet, SGD, MGDA** | 0.636 [0.614, 0.658] | 0.471 [0.449, 0.496] | 0.731 [0.717, 0.744] | 0.455 · 0.260 | 0.765 · 0.633 | 0.629 · 0.543 | 0.558 · 0.275 | 0.731 · 0.459 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.638 [0.617, 0.659] | 0.358 [0.340, 0.387] | 0.671 [0.654, 0.687] | 0.466 · 0.275 | 0.746 · 0.610 | 0.582 · 0.377 | 0.627 · 0.186 | 0.763 · 0.452 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.703 [0.681, 0.725] | 0.483 [0.461, 0.511] | 0.752 [0.737, 0.766] | 0.713 · 0.515 | 0.715 · 0.609 | 0.736 · 0.583 | 0.571 · 0.234 | 0.694 · 0.390 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.617 [0.594, 0.640] | 0.399 [0.369, 0.440] | 0.657 [0.636, 0.677] | 0.459 · 0.270 | 0.686 · 0.582 | 0.586 · 0.390 | 0.579 · 0.183 | 0.743 · 0.428 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.656 [0.635, 0.675] | 0.393 [0.364, 0.432] | 0.686 [0.669, 0.704] | 0.478 · 0.273 | 0.754 · 0.568 | 0.623 · 0.415 | 0.612 · 0.187 | 0.781 · 0.452 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.639 [0.618, 0.660] | 0.382 [0.356, 0.423] | 0.678 [0.661, 0.696] | 0.474 · 0.275 | 0.754 · 0.560 | 0.574 · 0.378 | 0.609 · 0.186 | 0.757 · 0.461 |
| **six-head small ResNet, SGD, UPGrad** | 0.667 [0.650, 0.685] | 0.442 [0.416, 0.481] | 0.718 [0.705, 0.731] | 0.733 · 0.574 | 0.766 · 0.593 | 0.534 · 0.407 | 0.547 · 0.182 | 0.718 · 0.386 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.589 · 0.468 | 0.398 · 0.005 | 0.462 · 0.554 | 0.538 · 0.169 |
| **six-head small ResNet, SGD, MGDA** | 0.540 · 0.480 | 0.470 · 0.005 | 0.484 · 0.561 | 0.495 · 0.111 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.442 · 0.407 | 0.402 · 0.010 | 0.471 · 0.431 | 0.499 · 0.108 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.619 · 0.525 | 0.448 · 0.005 | 0.462 · 0.561 | 0.525 · 0.113 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.449 · 0.468 | 0.341 · 0.007 | 0.479 · 0.507 | 0.504 · 0.117 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.459 · 0.410 | 0.412 · 0.009 | 0.506 · 0.494 | 0.499 · 0.109 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.435 · 0.422 | 0.404 · 0.010 | 0.490 · 0.467 | 0.497 · 0.111 |
| **six-head small ResNet, SGD, UPGrad** | 0.516 · 0.461 | 0.440 · 0.005 | 0.435 · 0.579 | 0.497 · 0.106 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.671 [0.654, 0.688] | 0.841 [0.833, 0.849] | 0.745 [0.733, 0.756] | 0.625 · 0.857 | 0.671 · 0.868 | 0.711 · 0.896 | 0.665 · 0.779 | 0.692 · 0.847 |
| **six-head small ResNet, SGD, MGDA** | 0.684 [0.670, 0.697] | 0.848 [0.838, 0.857] | 0.750 [0.737, 0.762] | 0.656 · 0.844 | 0.678 · 0.846 | 0.737 · 0.899 | 0.665 · 0.782 | 0.700 · 0.880 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.696 [0.684, 0.709] | 0.861 [0.854, 0.868] | 0.771 [0.761, 0.781] | 0.612 · 0.863 | 0.684 · 0.854 | 0.758 · 0.909 | 0.669 · 0.787 | 0.737 · 0.873 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.695 [0.681, 0.708] | 0.839 [0.826, 0.852] | 0.751 [0.738, 0.765] | 0.630 · 0.813 | 0.684 · 0.861 | 0.777 · 0.909 | 0.662 · 0.803 | 0.700 · 0.805 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.696 [0.679, 0.713] | 0.839 [0.825, 0.853] | 0.766 [0.753, 0.778] | 0.613 · 0.860 | 0.652 · 0.812 | 0.772 · 0.911 | 0.677 · 0.786 | 0.728 · 0.870 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.686 [0.670, 0.701] | 0.852 [0.844, 0.860] | 0.760 [0.749, 0.772] | 0.624 · 0.866 | 0.684 · 0.843 | 0.750 · 0.911 | 0.690 · 0.784 | 0.672 · 0.858 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.670 [0.653, 0.687] | 0.842 [0.833, 0.852] | 0.746 [0.734, 0.758] | 0.617 · 0.864 | 0.684 · 0.846 | 0.766 · 0.912 | 0.685 · 0.788 | 0.610 · 0.829 |
| **six-head small ResNet, SGD, UPGrad** | 0.684 [0.669, 0.699] | 0.844 [0.838, 0.853] | 0.755 [0.744, 0.766] | 0.656 · 0.875 | 0.658 · 0.858 | 0.755 · 0.919 | 0.656 · 0.777 | 0.717 · 0.882 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.500 · 0.539 | 0.586 · 0.949 | 0.505 · 0.372 | 0.471 · 0.744 |
| **six-head small ResNet, SGD, MGDA** | 0.465 · 0.523 | 0.483 · 0.971 | 0.533 · 0.416 | 0.492 · 0.713 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.493 · 0.582 | 0.490 · 0.973 | 0.545 · 0.500 | 0.496 · 0.701 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.510 · 0.548 | 0.535 · 0.966 | 0.528 · 0.420 | 0.512 · 0.717 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.522 · 0.609 | 0.537 · 0.948 | 0.538 · 0.481 | 0.524 · 0.712 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.475 · 0.540 | 0.543 · 0.970 | 0.525 · 0.449 | 0.535 · 0.709 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.466 · 0.541 | 0.483 · 0.965 | 0.516 · 0.378 | 0.545 · 0.726 |
| **six-head small ResNet, SGD, UPGrad** | 0.484 · 0.557 | 0.475 · 0.946 | 0.514 · 0.377 | 0.497 · 0.718 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.574 [0.553, 0.595] | 0.649 [0.626, 0.674] | 0.632 [0.614, 0.648] | 0.558 · 0.728 | 0.569 · 0.656 | 0.577 · 0.740 | 0.532 · 0.530 | 0.643 · 0.594 |
| **six-head small ResNet, SGD, MGDA** | 0.592 [0.576, 0.608] | 0.654 [0.631, 0.679] | 0.645 [0.627, 0.662] | 0.602 · 0.726 | 0.581 · 0.612 | 0.635 · 0.763 | 0.555 · 0.572 | 0.606 · 0.642 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.612 [0.597, 0.627] | 0.660 [0.641, 0.685] | 0.667 [0.653, 0.681] | 0.569 · 0.743 | 0.578 · 0.610 | 0.676 · 0.791 | 0.562 · 0.560 | 0.641 · 0.622 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.619 [0.602, 0.636] | 0.652 [0.630, 0.679] | 0.656 [0.640, 0.673] | 0.591 · 0.729 | 0.578 · 0.659 | 0.703 · 0.768 | 0.555 · 0.561 | 0.645 · 0.582 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.621 [0.602, 0.640] | 0.667 [0.647, 0.695] | 0.673 [0.657, 0.688] | 0.578 · 0.740 | 0.593 · 0.652 | 0.691 · 0.785 | 0.560 · 0.566 | 0.626 · 0.632 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.598 [0.580, 0.617] | 0.654 [0.635, 0.679] | 0.656 [0.640, 0.673] | 0.575 · 0.747 | 0.578 · 0.619 | 0.659 · 0.778 | 0.558 · 0.550 | 0.604 · 0.643 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.592 [0.571, 0.612] | 0.649 [0.628, 0.674] | 0.638 [0.622, 0.655] | 0.573 · 0.743 | 0.578 · 0.619 | 0.689 · 0.790 | 0.552 · 0.553 | 0.584 · 0.611 |
| **six-head small ResNet, SGD, UPGrad** | 0.583 [0.565, 0.599] | 0.658 [0.638, 0.680] | 0.647 [0.632, 0.663] | 0.576 · 0.744 | 0.576 · 0.675 | 0.656 · 0.812 | 0.519 · 0.533 | 0.614 · 0.642 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.500 · 0.539 | 0.505 · 0.372 | 0.471 · 0.744 |
| **six-head small ResNet, SGD, MGDA** | 0.465 · 0.523 | 0.533 · 0.416 | 0.492 · 0.713 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.493 · 0.582 | 0.545 · 0.500 | 0.496 · 0.701 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.510 · 0.548 | 0.528 · 0.420 | 0.512 · 0.717 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.522 · 0.609 | 0.538 · 0.481 | 0.524 · 0.712 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.475 · 0.540 | 0.525 · 0.449 | 0.535 · 0.709 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.466 · 0.541 | 0.516 · 0.378 | 0.545 · 0.726 |
| **six-head small ResNet, SGD, UPGrad** | 0.484 · 0.557 | 0.514 · 0.377 | 0.497 · 0.718 |
