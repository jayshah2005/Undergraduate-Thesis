# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 0.0005, dropout 0.25, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_dropout0.25_lr0.001`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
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
| **six-head small ResNet, SGD, LS** | 0.897 [0.885, 0.909] | 0.956 [0.946, 0.964] | 0.977 [0.973, 0.981] | 0.570 · 0.653 | 0.990 · 0.999 | 1.000 · 1.000 | 0.975 · 0.991 | 0.950 · 0.954 |
| **six-head small ResNet, SGD, MGDA** | 0.862 [0.848, 0.876] | 0.933 [0.921, 0.943] | 0.972 [0.967, 0.976] | 0.550 · 0.642 | 0.890 · 0.959 | 0.970 · 0.995 | 0.925 · 0.959 | 0.975 · 0.998 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.860 [0.845, 0.875] | 0.934 [0.924, 0.943] | 0.971 [0.966, 0.975] | 0.565 · 0.616 | 0.930 · 0.996 | 0.980 · 0.998 | 0.935 · 0.984 | 0.890 · 0.994 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.848 [0.832, 0.863] | 0.928 [0.919, 0.937] | 0.966 [0.961, 0.971] | 0.510 · 0.561 | 0.915 · 0.986 | 0.990 · 0.999 | 0.880 · 0.969 | 0.945 · 0.997 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.881 [0.866, 0.894] | 0.949 [0.942, 0.956] | 0.977 [0.973, 0.980] | 0.580 · 0.637 | 0.980 · 0.998 | 0.985 · 0.999 | 0.985 · 0.995 | 0.875 · 0.957 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.884 [0.870, 0.897] | 0.934 [0.925, 0.943] | 0.973 [0.968, 0.977] | 0.590 · 0.618 | 0.970 · 0.995 | 0.960 · 0.987 | 0.960 · 0.991 | 0.940 · 0.996 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.882 [0.868, 0.894] | 0.933 [0.924, 0.942] | 0.973 [0.969, 0.976] | 0.565 · 0.617 | 0.975 · 0.996 | 0.975 · 0.993 | 0.960 · 0.990 | 0.935 · 0.996 |
| **six-head small ResNet, SGD, UPGrad** | 0.904 [0.892, 0.915] | 0.956 [0.951, 0.961] | 0.978 [0.976, 0.980] | 0.595 · 0.599 | 0.995 · 0.999 | 0.995 · 1.000 | 0.975 · 0.995 | 0.960 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.605 [0.592, 0.617] | 0.472 [0.450, 0.498] | 0.656 [0.643, 0.668] | 0.516 · 0.517 | 0.701 · 0.589 | 0.500 · 0.409 | 0.518 · 0.212 | 0.708 · 0.417 |
| **six-head small ResNet, SGD, MGDA** | 0.582 [0.560, 0.605] | 0.452 [0.436, 0.477] | 0.640 [0.624, 0.655] | 0.449 · 0.338 | 0.693 · 0.599 | 0.604 · 0.538 | 0.549 · 0.222 | 0.719 · 0.400 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.578 [0.555, 0.599] | 0.400 [0.385, 0.426] | 0.608 [0.590, 0.627] | 0.424 · 0.332 | 0.709 · 0.576 | 0.543 · 0.435 | 0.514 · 0.207 | 0.671 · 0.423 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.678 [0.657, 0.699] | 0.488 [0.463, 0.522] | 0.699 [0.681, 0.717] | 0.573 · 0.519 | 0.719 · 0.606 | 0.743 · 0.571 | 0.468 · 0.215 | 0.713 · 0.479 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.580 [0.553, 0.605] | 0.428 [0.397, 0.468] | 0.607 [0.582, 0.632] | 0.426 · 0.330 | 0.683 · 0.632 | 0.536 · 0.439 | 0.505 · 0.193 | 0.669 · 0.447 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.583 [0.561, 0.606] | 0.438 [0.409, 0.478] | 0.620 [0.599, 0.641] | 0.426 · 0.330 | 0.701 · 0.600 | 0.560 · 0.499 | 0.480 · 0.202 | 0.683 · 0.464 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.572 [0.548, 0.596] | 0.395 [0.374, 0.427] | 0.593 [0.571, 0.615] | 0.424 · 0.332 | 0.678 · 0.650 | 0.543 · 0.432 | 0.496 · 0.188 | 0.694 · 0.468 |
| **six-head small ResNet, SGD, UPGrad** | 0.618 [0.601, 0.635] | 0.511 [0.483, 0.549] | 0.685 [0.669, 0.702] | 0.662 · 0.557 | 0.701 · 0.604 | 0.484 · 0.463 | 0.567 · 0.212 | 0.680 · 0.500 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.557 · 0.472 | 0.454 · 0.528 | 0.516 · 0.158 |
| **six-head small ResNet, SGD, MGDA** | 0.466 · 0.361 | 0.484 · 0.527 | 0.495 · 0.114 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.440 · 0.450 | 0.483 · 0.422 | 0.497 · 0.114 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.585 · 0.480 | 0.552 · 0.519 | 0.545 · 0.176 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.436 · 0.391 | 0.527 · 0.538 | 0.504 · 0.113 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.435 · 0.426 | 0.505 · 0.513 | 0.506 · 0.121 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.435 · 0.400 | 0.478 · 0.448 | 0.497 · 0.112 |
| **six-head small ResNet, SGD, UPGrad** | 0.509 · 0.553 | 0.470 · 0.536 | 0.473 · 0.097 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.639 [0.627, 0.651] | 0.348 [0.335, 0.367] | 0.682 [0.669, 0.695] | 0.600 · 0.372 | 0.791 · 0.578 | 0.500 · 0.405 | 0.575 · 0.207 | 0.670 · 0.230 |
| **six-head small ResNet, SGD, MGDA** | 0.638 [0.617, 0.659] | 0.439 [0.422, 0.463] | 0.732 [0.721, 0.743] | 0.454 · 0.259 | 0.774 · 0.591 | 0.633 · 0.533 | 0.623 · 0.221 | 0.794 · 0.397 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.640 [0.618, 0.661] | 0.377 [0.360, 0.403] | 0.690 [0.675, 0.704] | 0.462 · 0.274 | 0.777 · 0.562 | 0.582 · 0.384 | 0.603 · 0.205 | 0.744 · 0.419 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.735 [0.716, 0.755] | 0.469 [0.441, 0.504] | 0.765 [0.749, 0.779] | 0.646 · 0.483 | 0.798 · 0.596 | 0.785 · 0.565 | 0.508 · 0.207 | 0.782 · 0.475 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.621 [0.597, 0.646] | 0.364 [0.337, 0.405] | 0.658 [0.636, 0.680] | 0.459 · 0.269 | 0.704 · 0.497 | 0.590 · 0.400 | 0.566 · 0.188 | 0.714 · 0.421 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.641 [0.620, 0.662] | 0.407 [0.378, 0.447] | 0.690 [0.672, 0.709] | 0.470 · 0.271 | 0.750 · 0.564 | 0.607 · 0.454 | 0.558 · 0.198 | 0.755 · 0.460 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.631 [0.609, 0.653] | 0.352 [0.332, 0.383] | 0.667 [0.649, 0.686] | 0.466 · 0.274 | 0.723 · 0.465 | 0.586 · 0.383 | 0.586 · 0.184 | 0.767 · 0.463 |
| **six-head small ResNet, SGD, UPGrad** | 0.670 [0.655, 0.687] | 0.449 [0.423, 0.488] | 0.734 [0.719, 0.749] | 0.724 · 0.537 | 0.791 · 0.596 | 0.513 · 0.456 | 0.641 · 0.205 | 0.692 · 0.358 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.557 · 0.472 | 0.376 · 0.006 | 0.454 · 0.528 | 0.516 · 0.158 |
| **six-head small ResNet, SGD, MGDA** | 0.466 · 0.361 | 0.488 · 0.006 | 0.484 · 0.527 | 0.495 · 0.114 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.440 · 0.450 | 0.408 · 0.011 | 0.483 · 0.422 | 0.497 · 0.114 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.585 · 0.480 | 0.452 · 0.005 | 0.552 · 0.519 | 0.545 · 0.176 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.436 · 0.391 | 0.373 · 0.008 | 0.527 · 0.538 | 0.504 · 0.113 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.435 · 0.426 | 0.408 · 0.010 | 0.505 · 0.513 | 0.506 · 0.121 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.435 · 0.400 | 0.400 · 0.010 | 0.478 · 0.448 | 0.497 · 0.112 |
| **six-head small ResNet, SGD, UPGrad** | 0.509 · 0.553 | 0.430 · 0.006 | 0.470 · 0.536 | 0.473 · 0.097 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.688 [0.678, 0.698] | 0.842 [0.835, 0.851] | 0.756 [0.745, 0.767] | 0.674 · 0.825 | 0.688 · 0.872 | 0.707 · 0.901 | 0.669 · 0.768 | 0.717 · 0.868 |
| **six-head small ResNet, SGD, MGDA** | 0.661 [0.649, 0.674] | 0.841 [0.832, 0.849] | 0.743 [0.732, 0.754] | 0.653 · 0.845 | 0.696 · 0.837 | 0.708 · 0.895 | 0.619 · 0.784 | 0.686 · 0.875 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.694 [0.682, 0.707] | 0.857 [0.849, 0.865] | 0.767 [0.757, 0.777] | 0.614 · 0.863 | 0.684 · 0.848 | 0.758 · 0.908 | 0.669 · 0.786 | 0.731 · 0.868 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.668 [0.651, 0.685] | 0.830 [0.821, 0.841] | 0.744 [0.730, 0.757] | 0.599 · 0.850 | 0.689 · 0.843 | 0.738 · 0.884 | 0.673 · 0.765 | 0.682 · 0.862 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.706 [0.689, 0.722] | 0.849 [0.838, 0.860] | 0.765 [0.752, 0.778] | 0.625 · 0.860 | 0.683 · 0.828 | 0.788 · 0.911 | 0.688 · 0.797 | 0.718 · 0.866 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.704 [0.690, 0.719] | 0.856 [0.848, 0.864] | 0.768 [0.758, 0.780] | 0.615 · 0.866 | 0.694 · 0.842 | 0.763 · 0.908 | 0.688 · 0.784 | 0.732 · 0.879 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.670 [0.653, 0.687] | 0.841 [0.832, 0.851] | 0.745 [0.733, 0.757] | 0.617 · 0.864 | 0.684 · 0.846 | 0.766 · 0.912 | 0.692 · 0.786 | 0.604 · 0.828 |
| **six-head small ResNet, SGD, UPGrad** | 0.684 [0.671, 0.695] | 0.840 [0.832, 0.849] | 0.753 [0.742, 0.765] | 0.683 · 0.826 | 0.680 · 0.854 | 0.704 · 0.900 | 0.665 · 0.779 | 0.715 · 0.886 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.477 · 0.530 | 0.498 · 0.941 | 0.514 · 0.419 | 0.474 · 0.707 |
| **six-head small ResNet, SGD, MGDA** | 0.455 · 0.520 | 0.483 · 0.961 | 0.517 · 0.388 | 0.473 · 0.695 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.489 · 0.575 | 0.490 · 0.973 | 0.539 · 0.482 | 0.496 · 0.695 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.484 · 0.515 | 0.597 · 0.935 | 0.571 · 0.499 | 0.452 · 0.672 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.560 · 0.609 | 0.539 · 0.963 | 0.535 · 0.480 | 0.514 · 0.720 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.577 | 0.543 · 0.966 | 0.528 · 0.490 | 0.527 · 0.721 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.466 · 0.541 | 0.485 · 0.965 | 0.513 · 0.378 | 0.545 · 0.725 |
| **six-head small ResNet, SGD, UPGrad** | 0.482 · 0.513 | 0.551 · 0.948 | 0.520 · 0.442 | 0.462 · 0.713 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.581 [0.569, 0.594] | 0.647 [0.630, 0.668] | 0.643 [0.626, 0.660] | 0.592 · 0.714 | 0.584 · 0.667 | 0.571 · 0.753 | 0.562 · 0.544 | 0.614 · 0.589 |
| **six-head small ResNet, SGD, MGDA** | 0.584 [0.569, 0.600] | 0.640 [0.619, 0.665] | 0.636 [0.621, 0.650] | 0.597 · 0.727 | 0.596 · 0.626 | 0.600 · 0.744 | 0.570 · 0.566 | 0.629 · 0.632 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.609 [0.594, 0.625] | 0.656 [0.636, 0.681] | 0.664 [0.650, 0.679] | 0.568 · 0.743 | 0.578 · 0.622 | 0.676 · 0.789 | 0.562 · 0.563 | 0.635 · 0.584 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.566 [0.546, 0.586] | 0.621 [0.597, 0.649] | 0.625 [0.604, 0.645] | 0.501 · 0.674 | 0.582 · 0.624 | 0.615 · 0.747 | 0.561 · 0.520 | 0.629 · 0.619 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.628 [0.608, 0.648] | 0.669 [0.647, 0.697] | 0.671 [0.654, 0.688] | 0.587 · 0.740 | 0.591 · 0.647 | 0.716 · 0.784 | 0.589 · 0.599 | 0.612 · 0.635 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.618 [0.601, 0.635] | 0.668 [0.646, 0.693] | 0.668 [0.653, 0.683] | 0.575 · 0.748 | 0.585 · 0.625 | 0.688 · 0.783 | 0.574 · 0.550 | 0.623 · 0.641 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.592 [0.571, 0.611] | 0.649 [0.629, 0.673] | 0.638 [0.622, 0.654] | 0.568 · 0.743 | 0.578 · 0.622 | 0.689 · 0.789 | 0.566 · 0.554 | 0.578 · 0.611 |
| **six-head small ResNet, SGD, UPGrad** | 0.581 [0.566, 0.596] | 0.650 [0.631, 0.670] | 0.644 [0.627, 0.661] | 0.597 · 0.727 | 0.571 · 0.601 | 0.569 · 0.745 | 0.555 · 0.543 | 0.649 · 0.678 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.477 · 0.530 | 0.514 · 0.419 | 0.474 · 0.707 |
| **six-head small ResNet, SGD, MGDA** | 0.455 · 0.520 | 0.517 · 0.388 | 0.473 · 0.695 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.489 · 0.575 | 0.539 · 0.482 | 0.496 · 0.695 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.484 · 0.515 | 0.571 · 0.499 | 0.452 · 0.672 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.560 · 0.609 | 0.535 · 0.480 | 0.514 · 0.720 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.511 · 0.577 | 0.528 · 0.490 | 0.527 · 0.721 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.466 · 0.541 | 0.513 · 0.378 | 0.545 · 0.725 |
| **six-head small ResNet, SGD, UPGrad** | 0.482 · 0.513 | 0.520 · 0.442 | 0.462 · 0.713 |
