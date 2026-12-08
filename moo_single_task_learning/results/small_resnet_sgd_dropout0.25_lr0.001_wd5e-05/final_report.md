# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 5e-05, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001_wd5e-05`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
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
| **six-head small ResNet, SGD, LS** | 0.906 [0.894, 0.918] | 0.958 [0.951, 0.965] | 0.980 [0.977, 0.984] | 0.595 · 0.633 | 0.980 · 0.999 | 0.995 · 1.000 | 0.980 · 0.991 | 0.980 · 0.989 |
| **six-head small ResNet, SGD, MGDA** | 0.853 [0.837, 0.868] | 0.930 [0.920, 0.940] | 0.969 [0.964, 0.974] | 0.550 · 0.641 | 0.900 · 0.981 | 0.975 · 0.995 | 0.905 · 0.963 | 0.935 · 0.992 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.862 [0.847, 0.877] | 0.933 [0.922, 0.942] | 0.970 [0.965, 0.975] | 0.565 · 0.616 | 0.930 · 0.995 | 0.985 · 0.998 | 0.940 · 0.984 | 0.890 · 0.994 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.858 [0.843, 0.873] | 0.936 [0.926, 0.944] | 0.971 [0.966, 0.975] | 0.510 · 0.573 | 0.955 · 0.995 | 0.985 · 0.999 | 0.925 · 0.965 | 0.915 · 0.998 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.881 [0.867, 0.894] | 0.950 [0.941, 0.958] | 0.978 [0.974, 0.981] | 0.580 · 0.637 | 0.945 · 0.993 | 0.985 · 0.999 | 0.980 · 0.996 | 0.915 · 0.992 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.869 [0.854, 0.883] | 0.920 [0.909, 0.931] | 0.965 [0.959, 0.970] | 0.590 · 0.619 | 0.930 · 0.992 | 0.975 · 0.988 | 0.915 · 0.957 | 0.935 · 0.995 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.873 [0.858, 0.886] | 0.927 [0.917, 0.936] | 0.970 [0.965, 0.974] | 0.565 · 0.617 | 0.975 · 0.996 | 0.975 · 0.993 | 0.915 · 0.954 | 0.935 · 0.996 |
| **six-head small ResNet, SGD, UPGrad** | 0.889 [0.876, 0.901] | 0.959 [0.955, 0.964] | 0.980 [0.978, 0.983] | 0.570 · 0.600 | 0.985 · 0.999 | 0.985 · 0.999 | 0.985 · 0.996 | 0.920 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.607 [0.590, 0.625] | 0.511 [0.488, 0.537] | 0.672 [0.656, 0.688] | 0.577 · 0.522 | 0.701 · 0.650 | 0.493 · 0.376 | 0.474 · 0.210 | 0.723 · 0.416 |
| **six-head small ResNet, SGD, MGDA** | 0.553 [0.529, 0.577] | 0.409 [0.391, 0.434] | 0.607 [0.589, 0.627] | 0.451 · 0.339 | 0.693 · 0.629 | 0.593 · 0.561 | 0.492 · 0.197 | 0.588 · 0.406 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.579 [0.556, 0.601] | 0.401 [0.386, 0.428] | 0.609 [0.591, 0.628] | 0.424 · 0.332 | 0.709 · 0.569 | 0.538 · 0.436 | 0.522 · 0.207 | 0.671 · 0.424 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.631 [0.610, 0.651] | 0.487 [0.464, 0.518] | 0.681 [0.663, 0.699] | 0.541 · 0.517 | 0.676 · 0.575 | 0.677 · 0.602 | 0.551 · 0.237 | 0.690 · 0.456 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.566 [0.536, 0.594] | 0.402 [0.376, 0.441] | 0.588 [0.561, 0.614] | 0.426 · 0.330 | 0.681 · 0.632 | 0.531 · 0.439 | 0.514 · 0.181 | 0.600 · 0.442 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.586 [0.564, 0.608] | 0.423 [0.400, 0.456] | 0.621 [0.601, 0.641] | 0.430 · 0.334 | 0.701 · 0.561 | 0.560 · 0.500 | 0.493 · 0.198 | 0.692 · 0.458 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.578 [0.556, 0.599] | 0.407 [0.383, 0.443] | 0.602 [0.581, 0.624] | 0.424 · 0.332 | 0.707 · 0.585 | 0.535 · 0.434 | 0.500 · 0.206 | 0.694 · 0.467 |
| **six-head small ResNet, SGD, UPGrad** | 0.634 [0.618, 0.650] | 0.483 [0.459, 0.514] | 0.675 [0.660, 0.688] | 0.674 · 0.563 | 0.691 · 0.529 | 0.586 · 0.503 | 0.546 · 0.207 | 0.685 · 0.483 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.516 · 0.540 | 0.438 · 0.568 | 0.528 · 0.124 |
| **six-head small ResNet, SGD, MGDA** | 0.442 · 0.411 | 0.457 · 0.451 | 0.481 · 0.094 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.447 · 0.447 | 0.483 · 0.424 | 0.495 · 0.114 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.504 · 0.502 | 0.506 · 0.528 | 0.525 · 0.172 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.437 · 0.422 | 0.511 · 0.475 | 0.502 · 0.107 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.447 · 0.427 | 0.501 · 0.481 | 0.508 · 0.120 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.451 · 0.412 | 0.478 · 0.461 | 0.497 · 0.115 |
| **six-head small ResNet, SGD, UPGrad** | 0.507 · 0.482 | 0.478 · 0.526 | 0.486 · 0.108 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.674 [0.657, 0.691] | 0.489 [0.465, 0.516] | 0.737 [0.722, 0.751] | 0.693 · 0.512 | 0.791 · 0.636 | 0.507 · 0.311 | 0.549 · 0.200 | 0.769 · 0.394 |
| **six-head small ResNet, SGD, MGDA** | 0.579 [0.557, 0.602] | 0.343 [0.329, 0.368] | 0.654 [0.639, 0.669] | 0.455 · 0.259 | 0.774 · 0.617 | 0.626 · 0.556 | 0.567 · 0.192 | 0.517 · 0.305 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.640 [0.618, 0.661] | 0.378 [0.361, 0.404] | 0.690 [0.676, 0.705] | 0.462 · 0.274 | 0.777 · 0.554 | 0.579 · 0.386 | 0.609 · 0.205 | 0.744 · 0.419 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.701 [0.681, 0.719] | 0.464 [0.440, 0.496] | 0.752 [0.737, 0.766] | 0.632 · 0.480 | 0.755 · 0.566 | 0.701 · 0.595 | 0.630 · 0.225 | 0.769 · 0.450 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.608 [0.581, 0.633] | 0.342 [0.317, 0.379] | 0.646 [0.624, 0.668] | 0.459 · 0.269 | 0.699 · 0.499 | 0.586 · 0.400 | 0.588 · 0.171 | 0.634 · 0.410 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.643 [0.622, 0.664] | 0.385 [0.363, 0.420] | 0.688 [0.671, 0.706] | 0.473 · 0.275 | 0.747 · 0.477 | 0.607 · 0.455 | 0.573 · 0.194 | 0.762 · 0.453 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.636 [0.615, 0.657] | 0.377 [0.353, 0.415] | 0.679 [0.661, 0.697] | 0.462 · 0.273 | 0.754 · 0.545 | 0.577 · 0.385 | 0.588 · 0.201 | 0.767 · 0.462 |
| **six-head small ResNet, SGD, UPGrad** | 0.685 [0.669, 0.702] | 0.435 [0.414, 0.469] | 0.730 [0.717, 0.743] | 0.758 · 0.550 | 0.718 · 0.511 | 0.601 · 0.436 | 0.636 · 0.202 | 0.714 · 0.371 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.516 · 0.540 | 0.454 · 0.007 | 0.438 · 0.568 | 0.528 · 0.124 |
| **six-head small ResNet, SGD, MGDA** | 0.442 · 0.411 | 0.400 · 0.005 | 0.457 · 0.451 | 0.481 · 0.094 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.447 · 0.447 | 0.408 · 0.011 | 0.483 · 0.424 | 0.495 · 0.114 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.504 · 0.502 | 0.458 · 0.005 | 0.506 · 0.528 | 0.525 · 0.172 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.437 · 0.422 | 0.390 · 0.010 | 0.511 · 0.475 | 0.502 · 0.107 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.447 · 0.427 | 0.408 · 0.010 | 0.501 · 0.481 | 0.508 · 0.120 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.451 · 0.412 | 0.400 · 0.010 | 0.478 · 0.461 | 0.497 · 0.115 |
| **six-head small ResNet, SGD, UPGrad** | 0.507 · 0.482 | 0.406 · 0.007 | 0.478 · 0.526 | 0.486 · 0.108 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.696 [0.684, 0.706] | 0.855 [0.849, 0.863] | 0.769 [0.761, 0.777] | 0.670 · 0.854 | 0.691 · 0.872 | 0.767 · 0.915 | 0.665 · 0.777 | 0.708 · 0.879 |
| **six-head small ResNet, SGD, MGDA** | 0.681 [0.667, 0.694] | 0.845 [0.837, 0.854] | 0.746 [0.732, 0.759] | 0.653 · 0.844 | 0.692 · 0.866 | 0.710 · 0.900 | 0.667 · 0.787 | 0.701 · 0.866 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.695 [0.683, 0.708] | 0.857 [0.849, 0.864] | 0.767 [0.756, 0.777] | 0.617 · 0.863 | 0.684 · 0.848 | 0.758 · 0.908 | 0.669 · 0.786 | 0.731 · 0.868 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.683 [0.667, 0.699] | 0.837 [0.828, 0.846] | 0.750 [0.737, 0.762] | 0.547 · 0.816 | 0.684 · 0.859 | 0.737 · 0.862 | 0.671 · 0.781 | 0.717 · 0.873 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.715 [0.698, 0.731] | 0.843 [0.832, 0.854] | 0.771 [0.758, 0.784] | 0.622 · 0.860 | 0.683 · 0.828 | 0.780 · 0.911 | 0.715 · 0.792 | 0.731 · 0.859 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.686 [0.669, 0.703] | 0.846 [0.836, 0.856] | 0.757 [0.745, 0.770] | 0.610 · 0.865 | 0.694 · 0.841 | 0.787 · 0.908 | 0.665 · 0.785 | 0.675 · 0.858 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.671 [0.654, 0.689] | 0.841 [0.832, 0.851] | 0.745 [0.733, 0.757] | 0.617 · 0.864 | 0.684 · 0.846 | 0.766 · 0.912 | 0.692 · 0.786 | 0.610 · 0.828 |
| **six-head small ResNet, SGD, UPGrad** | 0.650 [0.634, 0.666] | 0.848 [0.839, 0.857] | 0.744 [0.732, 0.755] | 0.610 · 0.869 | 0.696 · 0.881 | 0.734 · 0.907 | 0.681 · 0.790 | 0.550 · 0.842 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.480 · 0.551 | 0.496 · 0.954 | 0.508 · 0.401 | 0.509 · 0.749 |
| **six-head small ResNet, SGD, MGDA** | 0.490 · 0.541 | 0.483 · 0.966 | 0.517 · 0.393 | 0.460 · 0.700 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.489 · 0.574 | 0.492 · 0.973 | 0.539 · 0.481 | 0.496 · 0.693 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.512 · 0.546 | 0.496 · 0.930 | 0.556 · 0.439 | 0.508 · 0.718 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.549 · 0.600 | 0.537 · 0.947 | 0.541 · 0.497 | 0.563 · 0.725 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.482 · 0.545 | 0.595 · 0.962 | 0.531 · 0.450 | 0.532 · 0.716 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.466 · 0.541 | 0.485 · 0.965 | 0.516 · 0.379 | 0.545 · 0.725 |
| **six-head small ResNet, SGD, UPGrad** | 0.481 · 0.538 | 0.498 · 0.961 | 0.480 · 0.379 | 0.508 · 0.739 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.601 [0.588, 0.614] | 0.673 [0.657, 0.692] | 0.662 [0.651, 0.674] | 0.587 · 0.744 | 0.585 · 0.642 | 0.675 · 0.796 | 0.562 · 0.547 | 0.633 · 0.622 |
| **six-head small ResNet, SGD, MGDA** | 0.584 [0.568, 0.600] | 0.643 [0.618, 0.669] | 0.636 [0.618, 0.654] | 0.597 · 0.727 | 0.590 · 0.638 | 0.591 · 0.753 | 0.555 · 0.577 | 0.605 · 0.607 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.609 [0.594, 0.625] | 0.655 [0.635, 0.680] | 0.664 [0.649, 0.678] | 0.568 · 0.743 | 0.578 · 0.621 | 0.676 · 0.790 | 0.562 · 0.563 | 0.635 · 0.583 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.601 [0.581, 0.622] | 0.643 [0.619, 0.670] | 0.633 [0.615, 0.652] | 0.521 · 0.703 | 0.578 · 0.626 | 0.635 · 0.753 | 0.538 · 0.541 | 0.658 · 0.625 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.632 [0.610, 0.652] | 0.675 [0.654, 0.700] | 0.680 [0.662, 0.697] | 0.587 · 0.739 | 0.591 · 0.646 | 0.704 · 0.783 | 0.607 · 0.602 | 0.601 · 0.594 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.608 [0.587, 0.628] | 0.659 [0.638, 0.684] | 0.657 [0.640, 0.674] | 0.554 · 0.746 | 0.585 · 0.623 | 0.737 · 0.789 | 0.548 · 0.548 | 0.613 · 0.642 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.593 [0.572, 0.613] | 0.649 [0.629, 0.673] | 0.638 [0.622, 0.654] | 0.568 · 0.743 | 0.578 · 0.623 | 0.689 · 0.789 | 0.566 · 0.554 | 0.584 · 0.611 |
| **six-head small ResNet, SGD, UPGrad** | 0.560 [0.540, 0.579] | 0.637 [0.611, 0.665] | 0.616 [0.597, 0.635] | 0.542 · 0.721 | 0.596 · 0.667 | 0.634 · 0.766 | 0.575 · 0.577 | 0.479 · 0.523 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.480 · 0.551 | 0.508 · 0.401 | 0.509 · 0.749 |
| **six-head small ResNet, SGD, MGDA** | 0.490 · 0.541 | 0.517 · 0.393 | 0.460 · 0.700 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.489 · 0.574 | 0.539 · 0.481 | 0.496 · 0.693 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.512 · 0.546 | 0.556 · 0.439 | 0.508 · 0.718 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.549 · 0.600 | 0.541 · 0.497 | 0.563 · 0.725 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.482 · 0.545 | 0.531 · 0.450 | 0.532 · 0.716 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.466 · 0.541 | 0.516 · 0.379 | 0.545 · 0.725 |
| **six-head small ResNet, SGD, UPGrad** | 0.481 · 0.538 | 0.480 · 0.379 | 0.508 · 0.739 |
