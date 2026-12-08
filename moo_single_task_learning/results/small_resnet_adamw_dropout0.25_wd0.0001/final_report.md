# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_dropout0.25_wd0.0001`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on folds 1, 2, 4; seeds 0–4 on folds 3, 5
- six-head small ResNet, AdamW, MGDA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on folds 3, 4, 5; seeds 0–4 on folds 1, 2
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, AdamW, UPGrad: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.869 [0.856, 0.881] | 0.951 [0.945, 0.958] | 0.974 [0.969, 0.978] | 0.445 · 0.608 | 0.980 · 0.999 | 1.000 · 1.000 | 0.975 · 0.995 | 0.945 · 1.000 |
| **six-head small ResNet, AdamW, MGDA** | 0.793 [0.775, 0.811] | 0.889 [0.877, 0.901] | 0.948 [0.942, 0.954] | 0.295 · 0.509 | 0.910 · 0.965 | 0.965 · 0.995 | 0.875 · 0.961 | 0.920 · 0.994 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.741 [0.726, 0.756] | 0.884 [0.872, 0.897] | 0.948 [0.942, 0.954] | 0.175 · 0.410 | 0.975 · 1.000 | 0.975 · 0.987 | 0.675 · 0.866 | 0.910 · 0.974 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.824 [0.808, 0.839] | 0.921 [0.911, 0.930] | 0.962 [0.957, 0.966] | 0.545 · 0.581 | 0.970 · 0.992 | 0.980 · 0.998 | 0.980 · 0.998 | 0.645 · 0.955 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.865 [0.848, 0.881] | 0.935 [0.922, 0.946] | 0.973 [0.968, 0.977] | 0.660 · 0.739 | 0.960 · 0.956 | 0.945 · 0.990 | 0.845 · 0.950 | 0.915 · 0.980 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.859 [0.845, 0.873] | 0.907 [0.895, 0.919] | 0.953 [0.945, 0.960] | 0.680 · 0.609 | 0.985 · 0.993 | 0.995 · 1.000 | 0.915 · 0.978 | 0.720 · 0.888 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.834 [0.820, 0.848] | 0.918 [0.908, 0.927] | 0.961 [0.955, 0.966] | 0.455 · 0.488 | 0.975 · 1.000 | 0.985 · 0.988 | 0.975 · 0.996 | 0.780 · 0.825 |
| **six-head small ResNet, AdamW, UPGrad** | 0.905 [0.894, 0.916] | 0.936 [0.924, 0.947] | 0.968 [0.961, 0.973] | 0.605 · 0.664 | 0.990 · 0.993 | 0.980 · 0.995 | 0.975 · 0.986 | 0.975 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.599 [0.583, 0.615] | 0.488 [0.463, 0.519] | 0.669 [0.653, 0.683] | 0.673 · 0.589 | 0.656 · 0.616 | 0.509 · 0.511 | 0.520 · 0.240 | 0.697 · 0.430 |
| **six-head small ResNet, AdamW, MGDA** | 0.568 [0.551, 0.585] | 0.426 [0.407, 0.452] | 0.604 [0.586, 0.620] | 0.491 · 0.454 | 0.662 · 0.556 | 0.532 · 0.500 | 0.506 · 0.231 | 0.541 · 0.512 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.598 [0.583, 0.613] | 0.469 [0.446, 0.497] | 0.648 [0.634, 0.662] | 0.657 · 0.604 | 0.701 · 0.607 | 0.500 · 0.495 | 0.511 · 0.302 | 0.691 · 0.387 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.647 [0.630, 0.663] | 0.497 [0.474, 0.528] | 0.689 [0.674, 0.704] | 0.643 · 0.601 | 0.707 · 0.636 | 0.663 · 0.575 | 0.529 · 0.253 | 0.680 · 0.425 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.652 [0.637, 0.667] | 0.483 [0.463, 0.510] | 0.686 [0.670, 0.700] | 0.634 · 0.514 | 0.693 · 0.615 | 0.500 · 0.629 | 0.570 · 0.317 | 0.712 · 0.456 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.571 [0.559, 0.584] | 0.442 [0.428, 0.465] | 0.627 [0.613, 0.642] | 0.526 · 0.513 | 0.579 · 0.575 | 0.500 · 0.586 | 0.533 · 0.216 | 0.718 · 0.382 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.619 [0.606, 0.633] | 0.454 [0.436, 0.479] | 0.641 [0.625, 0.656] | 0.633 · 0.512 | 0.709 · 0.628 | 0.500 · 0.345 | 0.502 · 0.189 | 0.700 · 0.409 |
| **six-head small ResNet, AdamW, UPGrad** | 0.593 [0.578, 0.609] | 0.492 [0.464, 0.522] | 0.662 [0.649, 0.676] | 0.611 · 0.605 | 0.701 · 0.627 | 0.496 · 0.445 | 0.533 · 0.323 | 0.713 · 0.391 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.471 · 0.454 | 0.424 · 0.548 | 0.500 · 0.091 |
| **six-head small ResNet, AdamW, MGDA** | 0.582 · 0.486 | 0.440 · 0.498 | 0.452 · 0.101 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.493 · 0.403 | 0.427 · 0.546 | 0.498 · 0.164 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.508 · 0.514 | 0.483 · 0.540 | 0.546 · 0.168 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.620 · 0.511 | 0.531 · 0.515 | 0.492 · 0.123 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.512 · 0.461 | 0.435 · 0.502 | 0.454 · 0.106 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.583 · 0.447 | 0.423 · 0.497 | 0.493 · 0.087 |
| **six-head small ResNet, AdamW, UPGrad** | 0.469 · 0.401 | 0.427 · 0.573 | 0.500 · 0.103 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.652 [0.635, 0.669] | 0.461 [0.436, 0.492] | 0.730 [0.718, 0.742] | 0.747 · 0.568 | 0.739 · 0.604 | 0.517 · 0.505 | 0.613 · 0.238 | 0.697 · 0.403 |
| **six-head small ResNet, AdamW, MGDA** | 0.610 [0.595, 0.626] | 0.381 [0.360, 0.408] | 0.653 [0.636, 0.668] | 0.622 · 0.427 | 0.729 · 0.534 | 0.533 · 0.363 | 0.551 · 0.195 | 0.530 · 0.487 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.643 [0.628, 0.657] | 0.420 [0.398, 0.449] | 0.693 [0.679, 0.707] | 0.712 · 0.585 | 0.791 · 0.594 | 0.385 · 0.272 | 0.607 · 0.296 | 0.768 · 0.376 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.699 [0.684, 0.713] | 0.455 [0.432, 0.484] | 0.739 [0.723, 0.753] | 0.757 · 0.595 | 0.644 · 0.519 | 0.689 · 0.544 | 0.622 · 0.240 | 0.757 · 0.423 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.695 [0.680, 0.709] | 0.452 [0.432, 0.479] | 0.731 [0.715, 0.746] | 0.711 · 0.482 | 0.783 · 0.604 | 0.500 · 0.570 | 0.581 · 0.302 | 0.780 · 0.445 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.634 [0.622, 0.645] | 0.399 [0.385, 0.424] | 0.694 [0.681, 0.707] | 0.545 · 0.479 | 0.699 · 0.565 | 0.500 · 0.578 | 0.627 · 0.207 | 0.801 · 0.379 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.678 [0.664, 0.690] | 0.441 [0.423, 0.467] | 0.732 [0.719, 0.744] | 0.711 · 0.500 | 0.795 · 0.617 | 0.500 · 0.334 | 0.554 · 0.177 | 0.781 · 0.409 |
| **six-head small ResNet, AdamW, UPGrad** | 0.642 [0.627, 0.656] | 0.414 [0.388, 0.447] | 0.715 [0.703, 0.727] | 0.668 · 0.586 | 0.791 · 0.619 | 0.503 · 0.442 | 0.627 · 0.314 | 0.698 · 0.259 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.471 · 0.454 | 0.442 · 0.005 | 0.424 · 0.548 | 0.500 · 0.091 |
| **six-head small ResNet, AdamW, MGDA** | 0.582 · 0.486 | 0.849 · 0.013 | 0.440 · 0.498 | 0.452 · 0.101 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.493 · 0.403 | 0.928 · 0.067 | 0.427 · 0.546 | 0.498 · 0.164 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.508 · 0.514 | 0.412 · 0.007 | 0.483 · 0.540 | 0.546 · 0.168 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.620 · 0.511 | 0.476 · 0.004 | 0.531 · 0.515 | 0.492 · 0.123 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.512 · 0.461 | 0.414 · 0.005 | 0.435 · 0.502 | 0.454 · 0.106 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.583 · 0.447 | 0.496 · 0.005 | 0.423 · 0.497 | 0.493 · 0.087 |
| **six-head small ResNet, AdamW, UPGrad** | 0.469 · 0.401 | 0.436 · 0.004 | 0.427 · 0.573 | 0.500 · 0.103 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.690 [0.674, 0.705] | 0.842 [0.835, 0.850] | 0.750 [0.740, 0.761] | 0.665 · 0.846 | 0.692 · 0.859 | 0.738 · 0.906 | 0.675 · 0.782 | 0.695 · 0.876 |
| **six-head small ResNet, AdamW, MGDA** | 0.658 [0.642, 0.675] | 0.820 [0.812, 0.829] | 0.725 [0.713, 0.737] | 0.568 · 0.744 | 0.692 · 0.858 | 0.672 · 0.876 | 0.662 · 0.773 | 0.709 · 0.863 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.694 [0.682, 0.709] | 0.827 [0.814, 0.842] | 0.735 [0.725, 0.745] | 0.658 · 0.804 | 0.698 · 0.855 | 0.773 · 0.907 | 0.656 · 0.814 | 0.673 · 0.870 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.685 [0.669, 0.702] | 0.853 [0.844, 0.861] | 0.752 [0.739, 0.763] | 0.663 · 0.877 | 0.678 · 0.855 | 0.770 · 0.865 | 0.637 · 0.813 | 0.701 · 0.854 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.670 [0.654, 0.686] | 0.838 [0.825, 0.850] | 0.736 [0.719, 0.752] | 0.662 · 0.877 | 0.692 · 0.871 | 0.695 · 0.894 | 0.652 · 0.783 | 0.678 · 0.852 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.634 [0.618, 0.652] | 0.825 [0.816, 0.835] | 0.716 [0.701, 0.731] | 0.602 · 0.837 | 0.608 · 0.870 | 0.729 · 0.907 | 0.652 · 0.796 | 0.573 · 0.776 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.673 [0.657, 0.688] | 0.848 [0.839, 0.856] | 0.745 [0.733, 0.756] | 0.568 · 0.836 | 0.693 · 0.867 | 0.773 · 0.890 | 0.663 · 0.808 | 0.632 · 0.873 |
| **six-head small ResNet, AdamW, UPGrad** | 0.702 [0.688, 0.716] | 0.840 [0.830, 0.850] | 0.755 [0.743, 0.766] | 0.672 · 0.830 | 0.688 · 0.872 | 0.748 · 0.872 | 0.694 · 0.803 | 0.720 · 0.874 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.471 · 0.521 | 0.539 · 0.946 | 0.508 · 0.359 | 0.532 · 0.704 |
| **six-head small ResNet, AdamW, MGDA** | 0.511 · 0.543 | 0.452 · 0.956 | 0.510 · 0.415 | 0.467 · 0.689 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.525 · 0.589 | 0.496 · 0.957 | 0.512 · 0.332 | 0.561 · 0.705 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.480 · 0.554 | 0.496 · 0.977 | 0.533 · 0.400 | 0.499 · 0.696 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.475 · 0.519 | 0.477 · 0.970 | 0.506 · 0.370 | 0.525 · 0.698 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.527 · 0.562 | 0.498 · 0.957 | 0.488 · 0.360 | 0.472 · 0.690 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.533 · 0.577 | 0.539 · 0.964 | 0.512 · 0.393 | 0.552 · 0.737 |
| **six-head small ResNet, AdamW, UPGrad** | 0.504 · 0.571 | 0.500 · 0.941 | 0.513 · 0.365 | 0.521 · 0.676 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.585 [0.568, 0.603] | 0.644 [0.625, 0.667] | 0.636 [0.620, 0.652] | 0.575 · 0.709 | 0.600 · 0.666 | 0.621 · 0.773 | 0.553 · 0.567 | 0.599 · 0.613 |
| **six-head small ResNet, AdamW, MGDA** | 0.575 [0.556, 0.595] | 0.627 [0.609, 0.647] | 0.627 [0.610, 0.643] | 0.536 · 0.675 | 0.590 · 0.641 | 0.576 · 0.681 | 0.555 · 0.552 | 0.631 · 0.652 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.598 [0.582, 0.614] | 0.634 [0.615, 0.656] | 0.623 [0.609, 0.637] | 0.623 · 0.755 | 0.525 · 0.648 | 0.696 · 0.788 | 0.495 · 0.552 | 0.629 · 0.584 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.599 [0.578, 0.619] | 0.642 [0.620, 0.670] | 0.635 [0.617, 0.652] | 0.579 · 0.735 | 0.587 · 0.585 | 0.695 · 0.763 | 0.529 · 0.540 | 0.638 · 0.627 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.570 [0.551, 0.590] | 0.612 [0.587, 0.646] | 0.619 [0.596, 0.642] | 0.570 · 0.726 | 0.590 · 0.663 | 0.589 · 0.759 | 0.510 · 0.484 | 0.640 · 0.586 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.560 [0.538, 0.580] | 0.594 [0.571, 0.624] | 0.588 [0.568, 0.610] | 0.578 · 0.681 | 0.530 · 0.623 | 0.598 · 0.792 | 0.534 · 0.525 | 0.549 · 0.612 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.600 [0.582, 0.617] | 0.653 [0.626, 0.682] | 0.636 [0.620, 0.651] | 0.546 · 0.715 | 0.607 · 0.655 | 0.672 · 0.811 | 0.508 · 0.551 | 0.616 · 0.637 |
| **six-head small ResNet, AdamW, UPGrad** | 0.603 [0.585, 0.620] | 0.637 [0.615, 0.663] | 0.643 [0.626, 0.659] | 0.588 · 0.701 | 0.584 · 0.659 | 0.643 · 0.789 | 0.573 · 0.557 | 0.645 · 0.623 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.471 · 0.521 | 0.508 · 0.359 | 0.532 · 0.704 |
| **six-head small ResNet, AdamW, MGDA** | 0.511 · 0.543 | 0.510 · 0.415 | 0.467 · 0.689 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.525 · 0.589 | 0.512 · 0.332 | 0.561 · 0.705 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.480 · 0.554 | 0.533 · 0.400 | 0.499 · 0.696 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.475 · 0.519 | 0.506 · 0.370 | 0.525 · 0.698 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.527 · 0.562 | 0.488 · 0.360 | 0.472 · 0.690 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.533 · 0.577 | 0.512 · 0.393 | 0.552 · 0.737 |
| **six-head small ResNet, AdamW, UPGrad** | 0.504 · 0.571 | 0.513 · 0.365 | 0.521 · 0.676 |
