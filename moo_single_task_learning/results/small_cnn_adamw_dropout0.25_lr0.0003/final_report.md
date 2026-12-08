# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_dropout0.25_lr0.0003`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, AdamW, MGDA: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head CNN, AdamW, MGDA-LN: seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5
- six-head CNN, AdamW, MGDA-LGN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, AdamW, UPGrad: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.888 [0.874, 0.901] | 0.951 [0.943, 0.958] | 0.978 [0.974, 0.981] | 0.615 · 0.642 | 0.970 · 0.999 | 0.975 · 0.991 | 0.985 · 0.997 | 0.895 · 0.991 |
| **six-head CNN, AdamW, MGDA** | 0.901 [0.890, 0.912] | 0.941 [0.930, 0.952] | 0.974 [0.968, 0.979] | 0.610 · 0.689 | 0.980 · 0.996 | 0.985 · 0.999 | 0.985 · 0.999 | 0.945 · 0.993 |
| **six-head CNN, AdamW, MGDA-GN** | 0.856 [0.843, 0.868] | 0.952 [0.943, 0.961] | 0.979 [0.974, 0.983] | 0.525 · 0.648 | 0.925 · 0.994 | 0.980 · 0.998 | 0.970 · 0.994 | 0.880 · 0.991 |
| **six-head CNN, AdamW, MGDA-LN** | 0.819 [0.804, 0.834] | 0.872 [0.856, 0.888] | 0.944 [0.937, 0.951] | 0.555 · 0.679 | 0.740 · 0.871 | 0.945 · 0.976 | 0.955 · 0.988 | 0.900 · 0.994 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.825 [0.808, 0.841] | 0.921 [0.907, 0.936] | 0.964 [0.958, 0.971] | 0.445 · 0.567 | 0.890 · 0.988 | 0.960 · 0.977 | 0.940 · 0.981 | 0.890 · 0.996 |
| **six-head CNN, AdamW, SVD-PGA** | 0.844 [0.828, 0.861] | 0.898 [0.885, 0.911] | 0.958 [0.952, 0.964] | 0.575 · 0.610 | 0.950 · 0.992 | 0.919 · 0.980 | 0.975 · 0.995 | 0.800 · 0.936 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.857 [0.843, 0.871] | 0.916 [0.902, 0.929] | 0.958 [0.951, 0.966] | 0.625 · 0.653 | 0.915 · 0.986 | 0.944 · 0.982 | 0.990 · 0.998 | 0.810 · 0.895 |
| **six-head CNN, AdamW, UPGrad** | 0.874 [0.860, 0.887] | 0.949 [0.940, 0.957] | 0.979 [0.974, 0.982] | 0.505 · 0.630 | 0.980 · 0.998 | 0.990 · 0.993 | 0.975 · 0.995 | 0.920 · 0.994 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.585 [0.571, 0.599] | 0.463 [0.446, 0.483] | 0.640 [0.627, 0.652] | 0.506 · 0.519 | 0.707 · 0.655 | 0.505 · 0.482 | 0.524 · 0.200 | 0.666 · 0.436 |
| **six-head CNN, AdamW, MGDA** | 0.559 [0.544, 0.575] | 0.469 [0.452, 0.490] | 0.643 [0.632, 0.653] | 0.566 · 0.538 | 0.632 · 0.618 | 0.478 · 0.440 | 0.515 · 0.222 | 0.708 · 0.441 |
| **six-head CNN, AdamW, MGDA-GN** | 0.612 [0.596, 0.627] | 0.515 [0.483, 0.551] | 0.684 [0.666, 0.699] | 0.633 · 0.585 | 0.693 · 0.686 | 0.490 · 0.461 | 0.535 · 0.214 | 0.713 · 0.478 |
| **six-head CNN, AdamW, MGDA-LN** | 0.607 [0.587, 0.626] | 0.448 [0.427, 0.476] | 0.629 [0.610, 0.648] | 0.485 · 0.509 | 0.662 · 0.653 | 0.624 · 0.564 | 0.554 · 0.214 | 0.692 · 0.502 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.607 [0.593, 0.621] | 0.455 [0.425, 0.491] | 0.644 [0.625, 0.661] | 0.624 · 0.563 | 0.668 · 0.641 | 0.512 · 0.651 | 0.566 · 0.211 | 0.708 · 0.383 |
| **six-head CNN, AdamW, SVD-PGA** | 0.581 [0.563, 0.600] | 0.437 [0.422, 0.460] | 0.635 [0.621, 0.649] | 0.600 · 0.571 | 0.650 · 0.605 | 0.495 · 0.573 | 0.504 · 0.266 | 0.687 · 0.446 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.639 [0.617, 0.659] | 0.478 [0.457, 0.505] | 0.675 [0.658, 0.693] | 0.554 · 0.564 | 0.724 · 0.570 | 0.674 · 0.578 | 0.562 · 0.252 | 0.676 · 0.470 |
| **six-head CNN, AdamW, UPGrad** | 0.620 [0.601, 0.638] | 0.479 [0.454, 0.513] | 0.674 [0.657, 0.690] | 0.602 · 0.527 | 0.701 · 0.585 | 0.574 · 0.542 | 0.552 · 0.215 | 0.658 · 0.419 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.486 · 0.472 | 0.443 · 0.540 | 0.560 · 0.121 |
| **six-head CNN, AdamW, MGDA** | 0.425 · 0.429 | 0.419 · 0.531 | 0.500 · 0.127 |
| **six-head CNN, AdamW, MGDA-GN** | 0.527 · 0.564 | 0.419 · 0.528 | 0.495 · 0.147 |
| **six-head CNN, AdamW, MGDA-LN** | 0.511 · 0.459 | 0.452 · 0.508 | 0.534 · 0.133 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.514 · 0.443 | 0.442 · 0.499 | 0.478 · 0.113 |
| **six-head CNN, AdamW, SVD-PGA** | 0.477 · 0.474 | 0.438 · 0.471 | 0.564 · 0.204 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.524 · 0.535 | 0.477 · 0.496 | 0.540 · 0.179 |
| **six-head CNN, AdamW, UPGrad** | 0.477 · 0.465 | 0.481 · 0.513 | 0.532 · 0.126 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.637 [0.623, 0.650] | 0.418 [0.399, 0.440] | 0.690 [0.679, 0.701] | 0.515 · 0.479 | 0.776 · 0.630 | 0.512 · 0.475 | 0.615 · 0.185 | 0.741 · 0.430 |
| **six-head CNN, AdamW, MGDA** | 0.615 [0.600, 0.629] | 0.447 [0.428, 0.469] | 0.716 [0.705, 0.726] | 0.596 · 0.497 | 0.689 · 0.595 | 0.486 · 0.435 | 0.594 · 0.207 | 0.795 · 0.436 |
| **six-head CNN, AdamW, MGDA-GN** | 0.674 [0.659, 0.688] | 0.487 [0.455, 0.522] | 0.747 [0.733, 0.760] | 0.738 · 0.579 | 0.740 · 0.619 | 0.508 · 0.457 | 0.618 · 0.200 | 0.769 · 0.473 |
| **six-head CNN, AdamW, MGDA-LN** | 0.667 [0.648, 0.684] | 0.415 [0.393, 0.446] | 0.697 [0.679, 0.712] | 0.479 · 0.476 | 0.728 · 0.602 | 0.681 · 0.556 | 0.642 · 0.199 | 0.780 · 0.500 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.678 [0.665, 0.690] | 0.434 [0.405, 0.472] | 0.714 [0.698, 0.729] | 0.731 · 0.554 | 0.741 · 0.618 | 0.514 · 0.638 | 0.651 · 0.195 | 0.795 · 0.380 |
| **six-head CNN, AdamW, SVD-PGA** | 0.639 [0.622, 0.656] | 0.409 [0.395, 0.432] | 0.693 [0.681, 0.706] | 0.716 · 0.566 | 0.702 · 0.585 | 0.496 · 0.563 | 0.548 · 0.245 | 0.765 · 0.444 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.703 [0.683, 0.723] | 0.455 [0.433, 0.482] | 0.741 [0.726, 0.755] | 0.668 · 0.556 | 0.797 · 0.559 | 0.737 · 0.571 | 0.604 · 0.231 | 0.711 · 0.444 |
| **six-head CNN, AdamW, UPGrad** | 0.702 [0.684, 0.719] | 0.471 [0.447, 0.504] | 0.762 [0.750, 0.773] | 0.726 · 0.522 | 0.791 · 0.579 | 0.601 · 0.534 | 0.636 · 0.200 | 0.746 · 0.417 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.486 · 0.472 | 0.392 · 0.004 | 0.443 · 0.540 | 0.560 · 0.121 |
| **six-head CNN, AdamW, MGDA** | 0.425 · 0.429 | 0.480 · 0.004 | 0.419 · 0.531 | 0.500 · 0.127 |
| **six-head CNN, AdamW, MGDA-GN** | 0.527 · 0.564 | 0.454 · 0.004 | 0.419 · 0.528 | 0.495 · 0.147 |
| **six-head CNN, AdamW, MGDA-LN** | 0.511 · 0.459 | 0.392 · 0.005 | 0.452 · 0.508 | 0.534 · 0.133 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.514 · 0.443 | 0.490 · 0.004 | 0.442 · 0.499 | 0.478 · 0.113 |
| **six-head CNN, AdamW, SVD-PGA** | 0.477 · 0.474 | 0.456 · 0.004 | 0.438 · 0.471 | 0.564 · 0.204 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.524 · 0.535 | 0.428 · 0.004 | 0.477 · 0.496 | 0.540 · 0.179 |
| **six-head CNN, AdamW, UPGrad** | 0.477 · 0.465 | 0.498 · 0.004 | 0.481 · 0.513 | 0.532 · 0.126 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.684 [0.670, 0.699] | 0.850 [0.841, 0.859] | 0.758 [0.746, 0.769] | 0.622 · 0.849 | 0.680 · 0.848 | 0.757 · 0.912 | 0.667 · 0.793 | 0.698 · 0.878 |
| **six-head CNN, AdamW, MGDA** | 0.682 [0.668, 0.697] | 0.840 [0.830, 0.851] | 0.747 [0.736, 0.757] | 0.638 · 0.823 | 0.647 · 0.845 | 0.749 · 0.903 | 0.677 · 0.808 | 0.724 · 0.878 |
| **six-head CNN, AdamW, MGDA-GN** | 0.670 [0.653, 0.688] | 0.835 [0.824, 0.847] | 0.750 [0.737, 0.763] | 0.605 · 0.811 | 0.609 · 0.811 | 0.755 · 0.911 | 0.669 · 0.783 | 0.689 · 0.865 |
| **six-head CNN, AdamW, MGDA-LN** | 0.684 [0.670, 0.699] | 0.833 [0.823, 0.843] | 0.742 [0.731, 0.753] | 0.682 · 0.867 | 0.695 · 0.809 | 0.690 · 0.881 | 0.679 · 0.794 | 0.705 · 0.880 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.666 [0.650, 0.682] | 0.836 [0.826, 0.847] | 0.736 [0.723, 0.748] | 0.635 · 0.862 | 0.672 · 0.811 | 0.733 · 0.908 | 0.637 · 0.782 | 0.698 · 0.882 |
| **six-head CNN, AdamW, SVD-PGA** | 0.667 [0.647, 0.687] | 0.821 [0.810, 0.833] | 0.721 [0.705, 0.736] | 0.649 · 0.840 | 0.631 · 0.804 | 0.738 · 0.884 | 0.700 · 0.810 | 0.650 · 0.838 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.688 [0.671, 0.704] | 0.844 [0.836, 0.854] | 0.754 [0.743, 0.765] | 0.593 · 0.803 | 0.674 · 0.853 | 0.762 · 0.909 | 0.708 · 0.800 | 0.664 · 0.877 |
| **six-head CNN, AdamW, UPGrad** | 0.696 [0.679, 0.712] | 0.845 [0.834, 0.855] | 0.758 [0.746, 0.770] | 0.649 · 0.791 | 0.665 · 0.810 | 0.734 · 0.897 | 0.685 · 0.805 | 0.720 · 0.872 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.479 · 0.529 | 0.496 · 0.952 | 0.507 · 0.373 | 0.502 · 0.720 |
| **six-head CNN, AdamW, MGDA** | 0.492 · 0.545 | 0.496 · 0.961 | 0.513 · 0.386 | 0.488 · 0.676 |
| **six-head CNN, AdamW, MGDA-GN** | 0.469 · 0.553 | 0.547 · 0.944 | 0.533 · 0.422 | 0.533 · 0.712 |
| **six-head CNN, AdamW, MGDA-LN** | 0.488 · 0.544 | 0.551 · 0.952 | 0.508 · 0.379 | 0.470 · 0.711 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.479 · 0.533 | 0.597 · 0.968 | 0.500 · 0.338 | 0.438 · 0.666 |
| **six-head CNN, AdamW, SVD-PGA** | 0.505 · 0.550 | 0.469 · 0.953 | 0.508 · 0.344 | 0.521 · 0.695 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.487 · 0.547 | 0.494 · 0.956 | 0.535 · 0.445 | 0.555 · 0.709 |
| **six-head CNN, AdamW, UPGrad** | 0.536 · 0.607 | 0.543 · 0.962 | 0.513 · 0.407 | 0.514 · 0.720 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.585 [0.567, 0.602] | 0.647 [0.623, 0.672] | 0.643 [0.626, 0.659] | 0.543 · 0.712 | 0.571 · 0.612 | 0.653 · 0.800 | 0.555 · 0.581 | 0.607 · 0.616 |
| **six-head CNN, AdamW, MGDA** | 0.589 [0.570, 0.606] | 0.632 [0.613, 0.654] | 0.632 [0.616, 0.647] | 0.531 · 0.681 | 0.598 · 0.661 | 0.654 · 0.750 | 0.568 · 0.576 | 0.630 · 0.615 |
| **six-head CNN, AdamW, MGDA-GN** | 0.596 [0.575, 0.618] | 0.650 [0.630, 0.673] | 0.645 [0.628, 0.663] | 0.560 · 0.742 | 0.561 · 0.597 | 0.651 · 0.802 | 0.553 · 0.573 | 0.626 · 0.596 |
| **six-head CNN, AdamW, MGDA-LN** | 0.577 [0.559, 0.594] | 0.647 [0.627, 0.672] | 0.634 [0.618, 0.649] | 0.587 · 0.752 | 0.590 · 0.656 | 0.560 · 0.692 | 0.568 · 0.594 | 0.624 · 0.668 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.548 [0.528, 0.567] | 0.613 [0.590, 0.639] | 0.615 [0.598, 0.633] | 0.511 · 0.722 | 0.583 · 0.589 | 0.597 · 0.774 | 0.507 · 0.511 | 0.607 · 0.649 |
| **six-head CNN, AdamW, SVD-PGA** | 0.586 [0.562, 0.609] | 0.616 [0.593, 0.646] | 0.615 [0.594, 0.634] | 0.576 · 0.750 | 0.610 · 0.646 | 0.621 · 0.724 | 0.579 · 0.576 | 0.593 · 0.537 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.609 [0.589, 0.630] | 0.651 [0.632, 0.672] | 0.650 [0.634, 0.666] | 0.572 · 0.739 | 0.576 · 0.636 | 0.658 · 0.779 | 0.593 · 0.621 | 0.592 · 0.628 |
| **six-head CNN, AdamW, UPGrad** | 0.601 [0.580, 0.622] | 0.662 [0.642, 0.683] | 0.658 [0.640, 0.675] | 0.584 · 0.729 | 0.617 · 0.637 | 0.609 · 0.778 | 0.574 · 0.564 | 0.577 · 0.606 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.479 · 0.529 | 0.507 · 0.373 | 0.502 · 0.720 |
| **six-head CNN, AdamW, MGDA** | 0.492 · 0.545 | 0.513 · 0.386 | 0.488 · 0.676 |
| **six-head CNN, AdamW, MGDA-GN** | 0.469 · 0.553 | 0.533 · 0.422 | 0.533 · 0.712 |
| **six-head CNN, AdamW, MGDA-LN** | 0.488 · 0.544 | 0.508 · 0.379 | 0.470 · 0.711 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.479 · 0.533 | 0.500 · 0.338 | 0.438 · 0.666 |
| **six-head CNN, AdamW, SVD-PGA** | 0.505 · 0.550 | 0.508 · 0.344 | 0.521 · 0.695 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.487 · 0.547 | 0.535 · 0.445 | 0.555 · 0.709 |
| **six-head CNN, AdamW, UPGrad** | 0.536 · 0.607 | 0.513 · 0.407 | 0.514 · 0.720 |
