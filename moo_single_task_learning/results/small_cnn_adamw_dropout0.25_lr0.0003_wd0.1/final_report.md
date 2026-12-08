# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003_wd0.1`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
- six-head CNN, AdamW, MGDA: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 3, 5; seeds 0–4 on folds 1, 2, 4
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.882 [0.871, 0.893] | 0.962 [0.956, 0.967] | 0.983 [0.980, 0.986] | 0.525 · 0.613 | 0.965 · 1.000 | 0.995 · 1.000 | 0.990 · 0.997 | 0.935 · 0.997 |
| **six-head CNN, AdamW, MGDA** | 0.839 [0.822, 0.855] | 0.927 [0.917, 0.938] | 0.966 [0.960, 0.971] | 0.495 · 0.585 | 0.910 · 0.986 | 0.955 · 0.995 | 0.950 · 0.984 | 0.885 · 0.972 |
| **six-head CNN, AdamW, MGDA-GN** | 0.881 [0.868, 0.893] | 0.948 [0.936, 0.958] | 0.976 [0.971, 0.981] | 0.595 · 0.667 | 0.990 · 1.000 | 0.960 · 0.982 | 0.995 · 0.995 | 0.865 · 0.971 |
| **six-head CNN, AdamW, MGDA-LN** | 0.853 [0.837, 0.868] | 0.935 [0.922, 0.947] | 0.970 [0.963, 0.976] | 0.470 · 0.585 | 0.985 · 1.000 | 0.945 · 0.971 | 0.965 · 0.989 | 0.900 · 0.999 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.885 [0.870, 0.899] | 0.946 [0.933, 0.958] | 0.978 [0.973, 0.983] | 0.615 · 0.672 | 0.980 · 0.997 | 0.950 · 0.969 | 0.975 · 0.995 | 0.905 · 0.991 |
| **six-head CNN, AdamW, SVD-PGA** | 0.859 [0.848, 0.871] | 0.942 [0.934, 0.949] | 0.974 [0.969, 0.978] | 0.535 · 0.653 | 0.980 · 0.998 | 0.990 · 0.999 | 0.980 · 0.998 | 0.810 · 0.943 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.875 [0.860, 0.889] | 0.929 [0.918, 0.939] | 0.967 [0.961, 0.973] | 0.655 · 0.639 | 0.945 · 0.993 | 0.944 · 0.982 | 0.960 · 0.987 | 0.870 · 0.983 |
| **six-head CNN, AdamW, UPGrad** | 0.879 [0.867, 0.891] | 0.965 [0.958, 0.971] | 0.986 [0.982, 0.988] | 0.500 · 0.635 | 0.985 · 1.000 | 0.980 · 0.993 | 0.975 · 0.997 | 0.955 · 0.997 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.607 [0.592, 0.622] | 0.468 [0.449, 0.492] | 0.655 [0.644, 0.666] | 0.596 · 0.511 | 0.707 · 0.622 | 0.500 · 0.463 | 0.565 · 0.224 | 0.702 · 0.434 |
| **six-head CNN, AdamW, MGDA** | 0.562 [0.546, 0.577] | 0.421 [0.402, 0.448] | 0.618 [0.603, 0.632] | 0.559 · 0.473 | 0.616 · 0.599 | 0.509 · 0.511 | 0.537 · 0.304 | 0.682 · 0.444 |
| **six-head CNN, AdamW, MGDA-GN** | 0.631 [0.616, 0.646] | 0.476 [0.457, 0.504] | 0.675 [0.662, 0.688] | 0.682 · 0.590 | 0.701 · 0.604 | 0.519 · 0.590 | 0.514 · 0.201 | 0.716 · 0.480 |
| **six-head CNN, AdamW, MGDA-LN** | 0.645 [0.629, 0.661] | 0.463 [0.439, 0.495] | 0.645 [0.629, 0.662] | 0.697 · 0.551 | 0.701 · 0.576 | 0.585 · 0.542 | 0.554 · 0.259 | 0.711 · 0.454 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.594 [0.576, 0.611] | 0.428 [0.407, 0.457] | 0.628 [0.613, 0.643] | 0.506 · 0.434 | 0.666 · 0.595 | 0.540 · 0.488 | 0.533 · 0.194 | 0.697 · 0.422 |
| **six-head CNN, AdamW, SVD-PGA** | 0.610 [0.592, 0.628] | 0.452 [0.437, 0.476] | 0.663 [0.650, 0.676] | 0.657 · 0.558 | 0.687 · 0.579 | 0.507 · 0.489 | 0.510 · 0.194 | 0.713 · 0.448 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.587 [0.574, 0.600] | 0.411 [0.394, 0.438] | 0.616 [0.600, 0.631] | 0.482 · 0.325 | 0.701 · 0.544 | 0.516 · 0.578 | 0.532 · 0.229 | 0.695 · 0.449 |
| **six-head CNN, AdamW, UPGrad** | 0.624 [0.610, 0.638] | 0.483 [0.459, 0.512] | 0.678 [0.662, 0.694] | 0.506 · 0.533 | 0.715 · 0.597 | 0.574 · 0.544 | 0.496 · 0.220 | 0.708 · 0.428 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.528 · 0.488 | 0.435 · 0.520 | 0.475 · 0.112 |
| **six-head CNN, AdamW, MGDA** | 0.472 · 0.476 | 0.431 · 0.470 | 0.510 · 0.127 |
| **six-head CNN, AdamW, MGDA-GN** | 0.533 · 0.500 | 0.469 · 0.501 | 0.513 · 0.127 |
| **six-head CNN, AdamW, MGDA-LN** | 0.537 · 0.459 | 0.465 · 0.485 | 0.513 · 0.143 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.511 · 0.501 | 0.450 · 0.525 | 0.541 · 0.152 |
| **six-head CNN, AdamW, SVD-PGA** | 0.512 · 0.493 | 0.427 · 0.464 | 0.533 · 0.142 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.518 · 0.428 | 0.423 · 0.480 | 0.541 · 0.112 |
| **six-head CNN, AdamW, UPGrad** | 0.575 · 0.580 | 0.450 · 0.520 | 0.541 · 0.139 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.676 [0.662, 0.688] | 0.438 [0.420, 0.464] | 0.710 [0.701, 0.720] | 0.685 · 0.486 | 0.795 · 0.609 | 0.500 · 0.453 | 0.645 · 0.208 | 0.786 · 0.429 |
| **six-head CNN, AdamW, MGDA** | 0.632 [0.617, 0.645] | 0.403 [0.383, 0.430] | 0.706 [0.693, 0.718] | 0.685 · 0.463 | 0.653 · 0.580 | 0.509 · 0.471 | 0.630 · 0.289 | 0.762 · 0.442 |
| **six-head CNN, AdamW, MGDA-GN** | 0.696 [0.682, 0.709] | 0.453 [0.434, 0.480] | 0.733 [0.721, 0.744] | 0.774 · 0.585 | 0.791 · 0.592 | 0.524 · 0.578 | 0.588 · 0.186 | 0.780 · 0.469 |
| **six-head CNN, AdamW, MGDA-LN** | 0.714 [0.699, 0.730] | 0.445 [0.419, 0.476] | 0.717 [0.701, 0.732] | 0.762 · 0.535 | 0.787 · 0.567 | 0.600 · 0.532 | 0.642 · 0.244 | 0.793 · 0.450 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.650 [0.634, 0.665] | 0.399 [0.377, 0.428] | 0.692 [0.679, 0.704] | 0.518 · 0.421 | 0.743 · 0.582 | 0.564 · 0.484 | 0.612 · 0.178 | 0.783 · 0.418 |
| **six-head CNN, AdamW, SVD-PGA** | 0.685 [0.668, 0.701] | 0.433 [0.419, 0.455] | 0.731 [0.720, 0.742] | 0.762 · 0.553 | 0.767 · 0.567 | 0.519 · 0.482 | 0.598 · 0.179 | 0.798 · 0.447 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.631 [0.617, 0.645] | 0.367 [0.349, 0.395] | 0.660 [0.645, 0.673] | 0.538 · 0.291 | 0.784 · 0.534 | 0.519 · 0.541 | 0.540 · 0.180 | 0.778 · 0.444 |
| **six-head CNN, AdamW, UPGrad** | 0.694 [0.681, 0.708] | 0.468 [0.446, 0.496] | 0.752 [0.740, 0.765] | 0.617 · 0.527 | 0.802 · 0.593 | 0.601 · 0.536 | 0.554 · 0.210 | 0.795 · 0.424 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.528 · 0.488 | 0.490 · 0.004 | 0.435 · 0.520 | 0.475 · 0.112 |
| **six-head CNN, AdamW, MGDA** | 0.472 · 0.476 | 0.490 · 0.006 | 0.431 · 0.470 | 0.510 · 0.127 |
| **six-head CNN, AdamW, MGDA-GN** | 0.533 · 0.500 | 0.486 · 0.004 | 0.469 · 0.501 | 0.513 · 0.127 |
| **six-head CNN, AdamW, MGDA-LN** | 0.537 · 0.459 | 0.484 · 0.004 | 0.465 · 0.485 | 0.513 · 0.143 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.511 · 0.501 | 0.408 · 0.004 | 0.450 · 0.525 | 0.541 · 0.152 |
| **six-head CNN, AdamW, SVD-PGA** | 0.512 · 0.493 | 0.496 · 0.004 | 0.427 · 0.464 | 0.533 · 0.142 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.518 · 0.428 | 0.371 · 0.004 | 0.423 · 0.480 | 0.541 · 0.112 |
| **six-head CNN, AdamW, UPGrad** | 0.575 · 0.580 | 0.462 · 0.005 | 0.450 · 0.520 | 0.541 · 0.139 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.696 [0.681, 0.710] | 0.847 [0.836, 0.858] | 0.756 [0.745, 0.767] | 0.651 · 0.817 | 0.673 · 0.828 | 0.731 · 0.912 | 0.692 · 0.800 | 0.741 · 0.883 |
| **six-head CNN, AdamW, MGDA** | 0.676 [0.662, 0.690] | 0.832 [0.822, 0.843] | 0.737 [0.725, 0.750] | 0.644 · 0.852 | 0.679 · 0.847 | 0.669 · 0.861 | 0.669 · 0.808 | 0.752 · 0.888 |
| **six-head CNN, AdamW, MGDA-GN** | 0.702 [0.685, 0.718] | 0.852 [0.842, 0.862] | 0.765 [0.752, 0.777] | 0.691 · 0.823 | 0.656 · 0.843 | 0.758 · 0.916 | 0.683 · 0.798 | 0.713 · 0.858 |
| **six-head CNN, AdamW, MGDA-LN** | 0.695 [0.677, 0.713] | 0.847 [0.833, 0.859] | 0.761 [0.747, 0.774] | 0.627 · 0.830 | 0.746 · 0.887 | 0.752 · 0.904 | 0.673 · 0.786 | 0.693 · 0.883 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.684 [0.667, 0.701] | 0.837 [0.827, 0.848] | 0.746 [0.734, 0.758] | 0.651 · 0.835 | 0.645 · 0.807 | 0.748 · 0.912 | 0.677 · 0.791 | 0.704 · 0.875 |
| **six-head CNN, AdamW, SVD-PGA** | 0.674 [0.654, 0.694] | 0.828 [0.818, 0.839] | 0.738 [0.724, 0.753] | 0.581 · 0.830 | 0.628 · 0.775 | 0.735 · 0.904 | 0.685 · 0.804 | 0.692 · 0.867 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.696 [0.678, 0.713] | 0.839 [0.831, 0.849] | 0.753 [0.740, 0.766] | 0.636 · 0.838 | 0.672 · 0.803 | 0.738 · 0.906 | 0.690 · 0.805 | 0.723 · 0.879 |
| **six-head CNN, AdamW, UPGrad** | 0.687 [0.669, 0.704] | 0.859 [0.851, 0.867] | 0.760 [0.749, 0.771] | 0.644 · 0.879 | 0.701 · 0.874 | 0.711 · 0.906 | 0.656 · 0.804 | 0.714 · 0.879 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.502 · 0.555 | 0.498 · 0.957 | 0.508 · 0.345 | 0.502 · 0.692 |
| **six-head CNN, AdamW, MGDA** | 0.514 · 0.601 | 0.490 · 0.956 | 0.520 · 0.405 | 0.425 · 0.658 |
| **six-head CNN, AdamW, MGDA-GN** | 0.512 · 0.584 | 0.545 · 0.963 | 0.514 · 0.438 | 0.541 · 0.748 |
| **six-head CNN, AdamW, MGDA-LN** | 0.491 · 0.571 | 0.490 · 0.952 | 0.522 · 0.405 | 0.552 · 0.739 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.466 · 0.519 | 0.539 · 0.952 | 0.513 · 0.364 | 0.530 · 0.703 |
| **six-head CNN, AdamW, SVD-PGA** | 0.486 · 0.523 | 0.529 · 0.959 | 0.550 · 0.432 | 0.542 · 0.708 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.525 · 0.562 | 0.527 · 0.949 | 0.538 · 0.438 | 0.543 · 0.737 |
| **six-head CNN, AdamW, UPGrad** | 0.555 · 0.587 | 0.492 · 0.973 | 0.514 · 0.378 | 0.472 · 0.713 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.590 [0.572, 0.608] | 0.640 [0.619, 0.666] | 0.641 [0.625, 0.656] | 0.562 · 0.712 | 0.564 · 0.597 | 0.608 · 0.784 | 0.573 · 0.571 | 0.660 · 0.645 |
| **six-head CNN, AdamW, MGDA** | 0.567 [0.549, 0.585] | 0.622 [0.600, 0.648] | 0.623 [0.605, 0.641] | 0.543 · 0.729 | 0.607 · 0.622 | 0.513 · 0.652 | 0.562 · 0.564 | 0.662 · 0.687 |
| **six-head CNN, AdamW, MGDA-GN** | 0.605 [0.584, 0.626] | 0.675 [0.653, 0.700] | 0.665 [0.647, 0.682] | 0.618 · 0.742 | 0.581 · 0.643 | 0.663 · 0.819 | 0.567 · 0.587 | 0.583 · 0.615 |
| **six-head CNN, AdamW, MGDA-LN** | 0.604 [0.582, 0.626] | 0.670 [0.642, 0.702] | 0.657 [0.637, 0.677] | 0.557 · 0.720 | 0.637 · 0.709 | 0.655 · 0.790 | 0.568 · 0.557 | 0.624 · 0.654 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.595 [0.574, 0.614] | 0.643 [0.623, 0.668] | 0.639 [0.622, 0.655] | 0.562 · 0.721 | 0.592 · 0.610 | 0.668 · 0.787 | 0.552 · 0.578 | 0.613 · 0.631 |
| **six-head CNN, AdamW, SVD-PGA** | 0.595 [0.571, 0.618] | 0.640 [0.621, 0.664] | 0.644 [0.627, 0.663] | 0.562 · 0.723 | 0.555 · 0.652 | 0.619 · 0.783 | 0.552 · 0.611 | 0.613 · 0.609 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.608 [0.587, 0.629] | 0.667 [0.648, 0.689] | 0.658 [0.641, 0.675] | 0.593 · 0.761 | 0.614 · 0.646 | 0.615 · 0.777 | 0.543 · 0.612 | 0.642 · 0.632 |
| **six-head CNN, AdamW, UPGrad** | 0.596 [0.573, 0.618] | 0.653 [0.632, 0.677] | 0.645 [0.628, 0.661] | 0.591 · 0.753 | 0.646 · 0.642 | 0.577 · 0.755 | 0.519 · 0.572 | 0.639 · 0.635 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.502 · 0.555 | 0.508 · 0.345 | 0.502 · 0.692 |
| **six-head CNN, AdamW, MGDA** | 0.514 · 0.601 | 0.520 · 0.405 | 0.425 · 0.658 |
| **six-head CNN, AdamW, MGDA-GN** | 0.512 · 0.584 | 0.514 · 0.438 | 0.541 · 0.748 |
| **six-head CNN, AdamW, MGDA-LN** | 0.491 · 0.571 | 0.522 · 0.405 | 0.552 · 0.739 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.466 · 0.519 | 0.513 · 0.364 | 0.530 · 0.703 |
| **six-head CNN, AdamW, SVD-PGA** | 0.486 · 0.523 | 0.550 · 0.432 | 0.542 · 0.708 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.525 · 0.562 | 0.538 · 0.438 | 0.543 · 0.737 |
| **six-head CNN, AdamW, UPGrad** | 0.555 · 0.587 | 0.514 · 0.378 | 0.472 · 0.713 |
