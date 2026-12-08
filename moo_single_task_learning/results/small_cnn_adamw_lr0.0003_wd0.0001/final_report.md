# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_lr0.0003_wd0.0001`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5
- six-head CNN, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.888 [0.875, 0.900] | 0.943 [0.931, 0.953] | 0.975 [0.971, 0.979] | 0.570 · 0.632 | 0.990 · 0.999 | 0.985 · 0.996 | 0.995 · 0.999 | 0.900 · 0.992 |
| **six-head CNN, AdamW, MGDA** | 0.846 [0.832, 0.859] | 0.918 [0.908, 0.927] | 0.964 [0.959, 0.969] | 0.455 · 0.471 | 0.960 · 0.991 | 0.955 · 0.995 | 0.915 · 0.971 | 0.945 · 0.986 |
| **six-head CNN, AdamW, MGDA-GN** | 0.874 [0.864, 0.884] | 0.946 [0.935, 0.957] | 0.976 [0.971, 0.981] | 0.510 · 0.736 | 0.975 · 0.987 | 0.965 · 0.983 | 0.985 · 0.999 | 0.935 · 1.000 |
| **six-head CNN, AdamW, MGDA-LN** | 0.882 [0.867, 0.898] | 0.936 [0.925, 0.947] | 0.969 [0.963, 0.975] | 0.680 · 0.627 | 0.940 · 0.989 | 0.965 · 0.982 | 0.925 · 0.986 | 0.900 · 0.985 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.835 [0.818, 0.852] | 0.911 [0.896, 0.925] | 0.962 [0.956, 0.969] | 0.650 · 0.676 | 0.840 · 0.923 | 0.954 · 0.982 | 0.885 · 0.969 | 0.845 · 0.971 |
| **six-head CNN, AdamW, SVD-PGA** | 0.844 [0.831, 0.857] | 0.911 [0.896, 0.924] | 0.957 [0.949, 0.964] | 0.460 · 0.582 | 0.965 · 0.992 | 0.950 · 0.983 | 0.980 · 0.989 | 0.865 · 0.873 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.870 [0.855, 0.884] | 0.950 [0.940, 0.958] | 0.975 [0.969, 0.980] | 0.595 · 0.712 | 0.940 · 0.992 | 0.995 · 0.997 | 0.945 · 0.981 | 0.875 · 0.970 |
| **six-head CNN, AdamW, UPGrad** | 0.885 [0.873, 0.897] | 0.957 [0.948, 0.964] | 0.980 [0.976, 0.983] | 0.540 · 0.622 | 0.980 · 0.998 | 0.985 · 0.991 | 0.990 · 1.000 | 0.930 · 0.997 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.626 [0.612, 0.639] | 0.491 [0.473, 0.515] | 0.677 [0.667, 0.687] | 0.646 · 0.581 | 0.709 · 0.609 | 0.484 · 0.455 | 0.588 · 0.342 | 0.698 · 0.484 |
| **six-head CNN, AdamW, MGDA** | 0.569 [0.553, 0.585] | 0.424 [0.406, 0.455] | 0.617 [0.605, 0.630] | 0.501 · 0.479 | 0.618 · 0.610 | 0.507 · 0.451 | 0.540 · 0.208 | 0.685 · 0.419 |
| **six-head CNN, AdamW, MGDA-GN** | 0.600 [0.581, 0.618] | 0.490 [0.463, 0.521] | 0.664 [0.647, 0.679] | 0.522 · 0.517 | 0.691 · 0.614 | 0.622 · 0.567 | 0.514 · 0.232 | 0.708 · 0.475 |
| **six-head CNN, AdamW, MGDA-LN** | 0.611 [0.591, 0.633] | 0.482 [0.459, 0.515] | 0.662 [0.646, 0.680] | 0.625 · 0.570 | 0.709 · 0.556 | 0.528 · 0.533 | 0.482 · 0.177 | 0.683 · 0.493 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.608 [0.587, 0.629] | 0.450 [0.430, 0.477] | 0.657 [0.638, 0.674] | 0.566 · 0.607 | 0.652 · 0.616 | 0.518 · 0.517 | 0.589 · 0.263 | 0.713 · 0.475 |
| **six-head CNN, AdamW, SVD-PGA** | 0.623 [0.604, 0.642] | 0.395 [0.379, 0.418] | 0.601 [0.580, 0.620] | 0.663 · 0.521 | 0.707 · 0.582 | 0.620 · 0.527 | 0.540 · 0.258 | 0.595 · 0.427 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.613 [0.597, 0.630] | 0.435 [0.422, 0.458] | 0.643 [0.630, 0.656] | 0.620 · 0.523 | 0.701 · 0.640 | 0.516 · 0.551 | 0.538 · 0.221 | 0.650 · 0.447 |
| **six-head CNN, AdamW, UPGrad** | 0.633 [0.616, 0.651] | 0.458 [0.437, 0.484] | 0.661 [0.645, 0.677] | 0.535 · 0.476 | 0.709 · 0.516 | 0.579 · 0.546 | 0.553 · 0.227 | 0.703 · 0.468 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.557 · 0.510 | 0.451 · 0.527 | 0.482 · 0.107 |
| **six-head CNN, AdamW, MGDA** | 0.475 · 0.472 | 0.465 · 0.471 | 0.525 · 0.127 |
| **six-head CNN, AdamW, MGDA-GN** | 0.440 · 0.443 | 0.478 · 0.560 | 0.492 · 0.104 |
| **six-head CNN, AdamW, MGDA-LN** | 0.499 · 0.488 | 0.481 · 0.531 | 0.513 · 0.160 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.529 · 0.526 | 0.435 · 0.459 | 0.500 · 0.130 |
| **six-head CNN, AdamW, SVD-PGA** | 0.530 · 0.405 | 0.479 · 0.429 | 0.490 · 0.100 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.566 · 0.516 | 0.435 · 0.447 | 0.512 · 0.105 |
| **six-head CNN, AdamW, UPGrad** | 0.601 · 0.503 | 0.450 · 0.507 | 0.486 · 0.124 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.674 [0.662, 0.685] | 0.464 [0.445, 0.487] | 0.737 [0.727, 0.746] | 0.652 · 0.552 | 0.799 · 0.597 | 0.489 · 0.451 | 0.644 · 0.328 | 0.777 · 0.481 |
| **six-head CNN, AdamW, MGDA** | 0.623 [0.608, 0.637] | 0.399 [0.380, 0.431] | 0.694 [0.683, 0.705] | 0.524 · 0.454 | 0.653 · 0.583 | 0.552 · 0.445 | 0.608 · 0.196 | 0.779 · 0.419 |
| **six-head CNN, AdamW, MGDA-GN** | 0.673 [0.655, 0.689] | 0.473 [0.445, 0.503] | 0.735 [0.722, 0.749] | 0.589 · 0.490 | 0.779 · 0.607 | 0.642 · 0.537 | 0.603 · 0.218 | 0.795 · 0.471 |
| **six-head CNN, AdamW, MGDA-LN** | 0.671 [0.652, 0.689] | 0.463 [0.439, 0.496] | 0.730 [0.715, 0.745] | 0.680 · 0.542 | 0.788 · 0.550 | 0.542 · 0.527 | 0.539 · 0.163 | 0.774 · 0.491 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.663 [0.642, 0.684] | 0.421 [0.400, 0.447] | 0.719 [0.704, 0.734] | 0.702 · 0.605 | 0.720 · 0.596 | 0.559 · 0.503 | 0.662 · 0.248 | 0.682 · 0.448 |
| **six-head CNN, AdamW, SVD-PGA** | 0.682 [0.664, 0.699] | 0.360 [0.345, 0.381] | 0.676 [0.659, 0.693] | 0.744 · 0.509 | 0.773 · 0.570 | 0.652 · 0.518 | 0.546 · 0.186 | 0.708 · 0.424 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.666 [0.651, 0.681] | 0.414 [0.400, 0.436] | 0.714 [0.704, 0.725] | 0.626 · 0.502 | 0.787 · 0.630 | 0.519 · 0.533 | 0.605 · 0.202 | 0.751 · 0.447 |
| **six-head CNN, AdamW, UPGrad** | 0.701 [0.684, 0.718] | 0.445 [0.423, 0.472] | 0.750 [0.738, 0.762] | 0.643 · 0.460 | 0.795 · 0.514 | 0.605 · 0.539 | 0.610 · 0.219 | 0.780 · 0.464 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.557 · 0.510 | 0.436 · 0.004 | 0.451 · 0.527 | 0.482 · 0.107 |
| **six-head CNN, AdamW, MGDA** | 0.475 · 0.472 | 0.410 · 0.004 | 0.465 · 0.471 | 0.525 · 0.127 |
| **six-head CNN, AdamW, MGDA-GN** | 0.440 · 0.443 | 0.492 · 0.005 | 0.478 · 0.560 | 0.492 · 0.104 |
| **six-head CNN, AdamW, MGDA-LN** | 0.499 · 0.488 | 0.492 · 0.004 | 0.481 · 0.531 | 0.513 · 0.160 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.529 · 0.526 | 0.416 · 0.005 | 0.435 · 0.459 | 0.500 · 0.130 |
| **six-head CNN, AdamW, SVD-PGA** | 0.530 · 0.405 | 0.414 · 0.004 | 0.479 · 0.429 | 0.490 · 0.100 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.566 · 0.516 | 0.430 · 0.005 | 0.435 · 0.447 | 0.512 · 0.105 |
| **six-head CNN, AdamW, UPGrad** | 0.601 · 0.503 | 0.472 · 0.006 | 0.450 · 0.507 | 0.486 · 0.124 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.684 [0.668, 0.698] | 0.847 [0.837, 0.860] | 0.758 [0.744, 0.771] | 0.628 · 0.815 | 0.689 · 0.864 | 0.686 · 0.909 | 0.667 · 0.783 | 0.736 · 0.882 |
| **six-head CNN, AdamW, MGDA** | 0.689 [0.673, 0.705] | 0.833 [0.824, 0.842] | 0.744 [0.733, 0.756] | 0.671 · 0.842 | 0.671 · 0.832 | 0.750 · 0.904 | 0.673 · 0.808 | 0.719 · 0.870 |
| **six-head CNN, AdamW, MGDA-GN** | 0.674 [0.658, 0.690] | 0.836 [0.827, 0.848] | 0.743 [0.731, 0.754] | 0.614 · 0.846 | 0.623 · 0.813 | 0.690 · 0.897 | 0.688 · 0.787 | 0.718 · 0.880 |
| **six-head CNN, AdamW, MGDA-LN** | 0.683 [0.666, 0.700] | 0.822 [0.807, 0.839] | 0.732 [0.718, 0.747] | 0.647 · 0.875 | 0.628 · 0.767 | 0.751 · 0.891 | 0.679 · 0.779 | 0.717 · 0.877 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.675 [0.657, 0.694] | 0.832 [0.816, 0.846] | 0.739 [0.724, 0.754] | 0.616 · 0.845 | 0.637 · 0.832 | 0.743 · 0.880 | 0.644 · 0.778 | 0.697 · 0.868 |
| **six-head CNN, AdamW, SVD-PGA** | 0.679 [0.662, 0.695] | 0.833 [0.823, 0.843] | 0.735 [0.721, 0.748] | 0.679 · 0.786 | 0.688 · 0.841 | 0.774 · 0.901 | 0.681 · 0.805 | 0.588 · 0.814 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.696 [0.685, 0.707] | 0.846 [0.839, 0.855] | 0.755 [0.745, 0.766] | 0.686 · 0.857 | 0.685 · 0.862 | 0.763 · 0.905 | 0.677 · 0.802 | 0.698 · 0.870 |
| **six-head CNN, AdamW, UPGrad** | 0.699 [0.682, 0.715] | 0.857 [0.849, 0.866] | 0.760 [0.748, 0.772] | 0.682 · 0.848 | 0.708 · 0.864 | 0.722 · 0.902 | 0.648 · 0.801 | 0.713 · 0.874 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.505 · 0.564 | 0.496 · 0.950 | 0.529 · 0.389 | 0.485 · 0.691 |
| **six-head CNN, AdamW, MGDA** | 0.518 · 0.544 | 0.481 · 0.955 | 0.533 · 0.435 | 0.510 · 0.682 |
| **six-head CNN, AdamW, MGDA-GN** | 0.510 · 0.555 | 0.541 · 0.950 | 0.513 · 0.373 | 0.499 · 0.697 |
| **six-head CNN, AdamW, MGDA-LN** | 0.476 · 0.535 | 0.529 · 0.959 | 0.510 · 0.382 | 0.537 · 0.715 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.512 · 0.546 | 0.527 · 0.960 | 0.515 · 0.375 | 0.546 · 0.738 |
| **six-head CNN, AdamW, SVD-PGA** | 0.512 · 0.582 | 0.490 · 0.955 | 0.466 · 0.315 | 0.554 · 0.714 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.470 · 0.516 | 0.498 · 0.958 | 0.520 · 0.443 | 0.523 · 0.727 |
| **six-head CNN, AdamW, UPGrad** | 0.545 · 0.619 | 0.556 · 0.965 | 0.516 · 0.359 | 0.493 · 0.708 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.572 [0.553, 0.590] | 0.638 [0.613, 0.664] | 0.642 [0.621, 0.660] | 0.553 · 0.688 | 0.595 · 0.606 | 0.524 · 0.770 | 0.524 · 0.558 | 0.652 · 0.625 |
| **six-head CNN, AdamW, MGDA** | 0.606 [0.586, 0.627] | 0.638 [0.619, 0.661] | 0.648 [0.632, 0.664] | 0.587 · 0.737 | 0.605 · 0.635 | 0.664 · 0.772 | 0.561 · 0.558 | 0.679 · 0.643 |
| **six-head CNN, AdamW, MGDA-GN** | 0.590 [0.571, 0.608] | 0.639 [0.622, 0.661] | 0.634 [0.618, 0.649] | 0.576 · 0.738 | 0.586 · 0.647 | 0.535 · 0.747 | 0.559 · 0.567 | 0.646 · 0.624 |
| **six-head CNN, AdamW, MGDA-LN** | 0.601 [0.582, 0.621] | 0.650 [0.627, 0.680] | 0.639 [0.619, 0.658] | 0.569 · 0.769 | 0.582 · 0.668 | 0.669 · 0.760 | 0.560 · 0.547 | 0.636 · 0.658 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.599 [0.577, 0.622] | 0.647 [0.623, 0.676] | 0.638 [0.619, 0.656] | 0.570 · 0.720 | 0.601 · 0.636 | 0.632 · 0.749 | 0.516 · 0.560 | 0.631 · 0.649 |
| **six-head CNN, AdamW, SVD-PGA** | 0.580 [0.560, 0.599] | 0.628 [0.608, 0.653] | 0.619 [0.599, 0.640] | 0.604 · 0.701 | 0.609 · 0.623 | 0.682 · 0.783 | 0.530 · 0.564 | 0.490 · 0.487 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.609 [0.596, 0.622] | 0.656 [0.634, 0.680] | 0.651 [0.636, 0.666] | 0.601 · 0.736 | 0.583 · 0.647 | 0.688 · 0.775 | 0.575 · 0.608 | 0.641 · 0.612 |
| **six-head CNN, AdamW, UPGrad** | 0.596 [0.575, 0.617] | 0.653 [0.631, 0.679] | 0.643 [0.625, 0.660] | 0.633 · 0.724 | 0.613 · 0.635 | 0.590 · 0.781 | 0.490 · 0.555 | 0.617 · 0.608 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.505 · 0.564 | 0.529 · 0.389 | 0.485 · 0.691 |
| **six-head CNN, AdamW, MGDA** | 0.518 · 0.544 | 0.533 · 0.435 | 0.510 · 0.682 |
| **six-head CNN, AdamW, MGDA-GN** | 0.510 · 0.555 | 0.513 · 0.373 | 0.499 · 0.697 |
| **six-head CNN, AdamW, MGDA-LN** | 0.476 · 0.535 | 0.510 · 0.382 | 0.537 · 0.715 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.512 · 0.546 | 0.515 · 0.375 | 0.546 · 0.738 |
| **six-head CNN, AdamW, SVD-PGA** | 0.512 · 0.582 | 0.466 · 0.315 | 0.554 · 0.714 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.470 · 0.516 | 0.520 · 0.443 | 0.523 · 0.727 |
| **six-head CNN, AdamW, UPGrad** | 0.545 · 0.619 | 0.516 · 0.359 | 0.493 · 0.708 |
