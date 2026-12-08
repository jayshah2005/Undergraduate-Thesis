# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.001, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.001_wd0.005`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LN: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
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
| **six-head small ResNet, SGD, LS** | 0.912 [0.901, 0.924] | 0.959 [0.952, 0.966] | 0.977 [0.972, 0.981] | 0.660 · 0.681 | 0.975 · 0.997 | 0.995 · 1.000 | 0.970 · 0.983 | 0.960 · 0.999 |
| **six-head small ResNet, SGD, MGDA** | 0.859 [0.843, 0.874] | 0.922 [0.909, 0.933] | 0.967 [0.962, 0.972] | 0.585 · 0.615 | 0.905 · 0.991 | 0.995 · 1.000 | 0.900 · 0.937 | 0.910 · 0.963 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.868 [0.853, 0.882] | 0.942 [0.933, 0.950] | 0.975 [0.971, 0.979] | 0.570 · 0.628 | 0.950 · 0.997 | 0.955 · 0.993 | 0.920 · 0.984 | 0.945 · 0.996 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.878 [0.865, 0.890] | 0.946 [0.939, 0.954] | 0.976 [0.972, 0.979] | 0.540 · 0.563 | 0.935 · 0.991 | 0.995 · 1.000 | 0.955 · 0.979 | 0.965 · 0.998 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.885 [0.872, 0.897] | 0.941 [0.932, 0.949] | 0.974 [0.970, 0.977] | 0.595 · 0.623 | 0.980 · 0.998 | 0.995 · 0.999 | 0.965 · 0.991 | 0.890 · 0.963 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.885 [0.871, 0.898] | 0.934 [0.924, 0.943] | 0.973 [0.968, 0.977] | 0.580 · 0.626 | 0.955 · 0.997 | 0.975 · 0.989 | 0.945 · 0.986 | 0.970 · 0.994 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.870 [0.855, 0.883] | 0.929 [0.918, 0.940] | 0.971 [0.965, 0.975] | 0.570 · 0.626 | 0.950 · 0.993 | 0.985 · 0.991 | 0.960 · 0.989 | 0.885 · 0.985 |
| **six-head small ResNet, SGD, UPGrad** | 0.887 [0.873, 0.900] | 0.962 [0.957, 0.967] | 0.983 [0.980, 0.986] | 0.600 · 0.633 | 0.955 · 0.999 | 0.990 · 1.000 | 0.980 · 0.997 | 0.910 · 0.999 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.623 [0.604, 0.641] | 0.507 [0.484, 0.537] | 0.693 [0.678, 0.707] | 0.605 · 0.570 | 0.697 · 0.641 | 0.573 · 0.479 | 0.518 · 0.233 | 0.688 · 0.435 |
| **six-head small ResNet, SGD, MGDA** | 0.537 [0.515, 0.559] | 0.382 [0.369, 0.406] | 0.574 [0.556, 0.592] | 0.443 · 0.329 | 0.687 · 0.654 | 0.557 · 0.513 | 0.546 · 0.219 | 0.586 · 0.406 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.584 [0.563, 0.604] | 0.396 [0.377, 0.426] | 0.594 [0.574, 0.614] | 0.448 · 0.350 | 0.697 · 0.615 | 0.549 · 0.460 | 0.533 · 0.212 | 0.700 · 0.447 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.617 [0.601, 0.632] | 0.501 [0.479, 0.529] | 0.674 [0.661, 0.687] | 0.663 · 0.553 | 0.701 · 0.625 | 0.530 · 0.494 | 0.537 · 0.184 | 0.710 · 0.461 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.602 [0.580, 0.625] | 0.426 [0.404, 0.457] | 0.624 [0.603, 0.645] | 0.468 · 0.344 | 0.701 · 0.619 | 0.566 · 0.475 | 0.519 · 0.209 | 0.716 · 0.462 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.601 [0.579, 0.622] | 0.390 [0.372, 0.418] | 0.600 [0.581, 0.620] | 0.482 · 0.351 | 0.693 · 0.614 | 0.571 · 0.478 | 0.525 · 0.226 | 0.695 · 0.461 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.596 [0.574, 0.617] | 0.421 [0.401, 0.453] | 0.626 [0.608, 0.642] | 0.586 · 0.477 | 0.678 · 0.624 | 0.549 · 0.459 | 0.528 · 0.220 | 0.687 · 0.470 |
| **six-head small ResNet, SGD, UPGrad** | 0.615 [0.597, 0.630] | 0.500 [0.471, 0.534] | 0.664 [0.649, 0.677] | 0.652 · 0.592 | 0.701 · 0.609 | 0.438 · 0.364 | 0.573 · 0.226 | 0.707 · 0.447 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.469 · 0.479 | 0.470 · 0.550 | 0.501 · 0.168 |
| **six-head small ResNet, SGD, MGDA** | 0.392 · 0.338 | 0.450 · 0.444 | 0.484 · 0.092 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.455 · 0.424 | 0.471 · 0.435 | 0.504 · 0.117 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.503 · 0.483 | 0.436 · 0.557 | 0.513 · 0.145 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.472 · 0.454 | 0.506 · 0.477 | 0.530 · 0.122 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.473 · 0.374 | 0.497 · 0.489 | 0.513 · 0.122 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.437 · 0.397 | 0.470 · 0.453 | 0.535 · 0.129 |
| **six-head small ResNet, SGD, UPGrad** | 0.497 · 0.499 | 0.469 · 0.554 | 0.473 · 0.099 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.676 [0.660, 0.694] | 0.388 [0.375, 0.408] | 0.726 [0.713, 0.739] | 0.725 · 0.564 | 0.791 · 0.638 | 0.627 · 0.477 | 0.606 · 0.223 | 0.613 · 0.226 |
| **six-head small ResNet, SGD, MGDA** | 0.569 [0.549, 0.590] | 0.319 [0.307, 0.339] | 0.632 [0.617, 0.647] | 0.469 · 0.277 | 0.744 · 0.645 | 0.608 · 0.500 | 0.636 · 0.210 | 0.505 · 0.284 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.650 [0.630, 0.668] | 0.374 [0.355, 0.406] | 0.681 [0.665, 0.696] | 0.483 · 0.288 | 0.783 · 0.601 | 0.577 · 0.403 | 0.627 · 0.205 | 0.781 · 0.443 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.676 [0.660, 0.692] | 0.466 [0.441, 0.496] | 0.739 [0.726, 0.751] | 0.739 · 0.544 | 0.769 · 0.611 | 0.540 · 0.490 | 0.630 · 0.178 | 0.748 · 0.379 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.660 [0.640, 0.680] | 0.399 [0.376, 0.431] | 0.694 [0.677, 0.710] | 0.496 · 0.282 | 0.778 · 0.604 | 0.606 · 0.427 | 0.597 · 0.198 | 0.783 · 0.457 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.666 [0.647, 0.685] | 0.367 [0.348, 0.396] | 0.685 [0.670, 0.700] | 0.533 · 0.294 | 0.783 · 0.602 | 0.592 · 0.410 | 0.606 · 0.217 | 0.778 · 0.457 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.665 [0.644, 0.685] | 0.406 [0.384, 0.440] | 0.714 [0.700, 0.727] | 0.628 · 0.451 | 0.767 · 0.612 | 0.581 · 0.402 | 0.618 · 0.211 | 0.765 · 0.466 |
| **six-head small ResNet, SGD, UPGrad** | 0.690 [0.674, 0.705] | 0.484 [0.455, 0.517] | 0.733 [0.721, 0.744] | 0.730 · 0.584 | 0.791 · 0.597 | 0.504 · 0.347 | 0.650 · 0.214 | 0.780 · 0.440 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.469 · 0.479 | 0.400 · 0.005 | 0.470 · 0.550 | 0.501 · 0.168 |
| **six-head small ResNet, SGD, MGDA** | 0.392 · 0.338 | 0.408 · 0.007 | 0.450 · 0.444 | 0.484 · 0.092 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.455 · 0.424 | 0.418 · 0.011 | 0.471 · 0.435 | 0.504 · 0.117 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.503 · 0.483 | 0.454 · 0.004 | 0.436 · 0.557 | 0.513 · 0.145 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.472 · 0.454 | 0.412 · 0.009 | 0.506 · 0.477 | 0.530 · 0.122 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.473 · 0.374 | 0.426 · 0.012 | 0.497 · 0.489 | 0.513 · 0.122 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.437 · 0.397 | 0.472 · 0.019 | 0.470 · 0.453 | 0.535 · 0.129 |
| **six-head small ResNet, SGD, UPGrad** | 0.497 · 0.499 | 0.490 · 0.004 | 0.469 · 0.554 | 0.473 · 0.099 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.696 [0.684, 0.708] | 0.840 [0.833, 0.848] | 0.755 [0.742, 0.766] | 0.639 · 0.853 | 0.684 · 0.863 | 0.727 · 0.866 | 0.671 · 0.771 | 0.750 · 0.875 |
| **six-head small ResNet, SGD, MGDA** | 0.667 [0.652, 0.684] | 0.835 [0.826, 0.844] | 0.740 [0.728, 0.753] | 0.595 · 0.839 | 0.684 · 0.856 | 0.719 · 0.892 | 0.667 · 0.786 | 0.633 · 0.798 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.656 [0.641, 0.672] | 0.838 [0.828, 0.848] | 0.738 [0.726, 0.749] | 0.628 · 0.855 | 0.680 · 0.847 | 0.766 · 0.908 | 0.685 · 0.788 | 0.562 · 0.821 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.684 [0.667, 0.701] | 0.847 [0.838, 0.857] | 0.758 [0.745, 0.771] | 0.587 · 0.823 | 0.676 · 0.855 | 0.743 · 0.913 | 0.671 · 0.793 | 0.713 · 0.864 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.694 [0.679, 0.709] | 0.842 [0.833, 0.853] | 0.760 [0.748, 0.771] | 0.639 · 0.852 | 0.703 · 0.864 | 0.735 · 0.905 | 0.660 · 0.789 | 0.721 · 0.822 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.691 [0.678, 0.705] | 0.853 [0.845, 0.861] | 0.763 [0.752, 0.773] | 0.656 · 0.857 | 0.684 · 0.859 | 0.780 · 0.906 | 0.683 · 0.787 | 0.669 · 0.871 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.653 [0.637, 0.669] | 0.838 [0.829, 0.847] | 0.739 [0.728, 0.750] | 0.634 · 0.857 | 0.680 · 0.847 | 0.759 · 0.907 | 0.675 · 0.788 | 0.565 · 0.825 |
| **six-head small ResNet, SGD, UPGrad** | 0.689 [0.677, 0.701] | 0.849 [0.842, 0.857] | 0.757 [0.748, 0.765] | 0.667 · 0.836 | 0.688 · 0.868 | 0.695 · 0.908 | 0.675 · 0.786 | 0.729 · 0.877 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.500 · 0.539 | 0.498 · 0.927 | 0.510 · 0.367 | 0.499 · 0.716 |
| **six-head small ResNet, SGD, MGDA** | 0.494 · 0.528 | 0.518 · 0.962 | 0.547 · 0.448 | 0.478 · 0.697 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.469 · 0.534 | 0.492 · 0.963 | 0.468 · 0.358 | 0.529 · 0.728 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.505 · 0.553 | 0.494 · 0.955 | 0.532 · 0.444 | 0.474 · 0.675 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.517 · 0.592 | 0.642 · 0.953 | 0.525 · 0.461 | 0.486 · 0.715 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.472 · 0.552 | 0.545 · 0.964 | 0.522 · 0.438 | 0.531 · 0.724 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.473 · 0.533 | 0.490 · 0.967 | 0.476 · 0.367 | 0.521 · 0.721 |
| **six-head small ResNet, SGD, UPGrad** | 0.496 · 0.560 | 0.498 · 0.955 | 0.506 · 0.365 | 0.465 · 0.705 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.591 [0.576, 0.606] | 0.649 [0.631, 0.671] | 0.639 [0.622, 0.657] | 0.561 · 0.721 | 0.578 · 0.673 | 0.607 · 0.790 | 0.554 · 0.501 | 0.641 · 0.597 |
| **six-head small ResNet, SGD, MGDA** | 0.581 [0.563, 0.600] | 0.639 [0.619, 0.662] | 0.639 [0.623, 0.656] | 0.539 · 0.699 | 0.578 · 0.611 | 0.589 · 0.718 | 0.555 · 0.551 | 0.602 · 0.637 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.576 [0.558, 0.592] | 0.645 [0.622, 0.670] | 0.628 [0.613, 0.642] | 0.569 · 0.732 | 0.571 · 0.624 | 0.689 · 0.787 | 0.574 · 0.557 | 0.535 · 0.579 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.583 [0.562, 0.604] | 0.633 [0.610, 0.662] | 0.643 [0.624, 0.663] | 0.520 · 0.684 | 0.560 · 0.564 | 0.632 · 0.788 | 0.554 · 0.563 | 0.609 · 0.596 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.607 [0.590, 0.625] | 0.664 [0.643, 0.690] | 0.664 [0.650, 0.678] | 0.586 · 0.733 | 0.609 · 0.654 | 0.639 · 0.778 | 0.548 · 0.584 | 0.633 · 0.639 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.601 [0.585, 0.617] | 0.664 [0.643, 0.688] | 0.659 [0.644, 0.674] | 0.580 · 0.733 | 0.578 · 0.631 | 0.704 · 0.776 | 0.575 · 0.556 | 0.595 · 0.644 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.573 [0.556, 0.591] | 0.642 [0.622, 0.664] | 0.629 [0.614, 0.642] | 0.573 · 0.732 | 0.578 · 0.631 | 0.682 · 0.780 | 0.553 · 0.553 | 0.544 · 0.572 |
| **six-head small ResNet, SGD, UPGrad** | 0.577 [0.562, 0.592] | 0.651 [0.635, 0.670] | 0.643 [0.630, 0.656] | 0.582 · 0.738 | 0.584 · 0.652 | 0.547 · 0.761 | 0.553 · 0.529 | 0.636 · 0.618 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.500 · 0.539 | 0.510 · 0.367 | 0.499 · 0.716 |
| **six-head small ResNet, SGD, MGDA** | 0.494 · 0.528 | 0.547 · 0.448 | 0.478 · 0.697 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.469 · 0.534 | 0.468 · 0.358 | 0.529 · 0.728 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.505 · 0.553 | 0.532 · 0.444 | 0.474 · 0.675 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.517 · 0.592 | 0.525 · 0.461 | 0.486 · 0.715 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.472 · 0.552 | 0.522 · 0.438 | 0.531 · 0.724 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.473 · 0.533 | 0.476 · 0.367 | 0.521 · 0.721 |
| **six-head small ResNet, SGD, UPGrad** | 0.496 · 0.560 | 0.506 · 0.365 | 0.465 · 0.705 |
