# Six-head CNN (MOO): CNN, SGD, 204 bands

**Training.** SGD lr 0.03, weight decay 5e-05, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_sgd_lr0.03_wd5e-05`.

**What finished.**

- six-head CNN, SGD, LS: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head CNN, SGD, MGDA: seed 0 on all 5 folds
- six-head CNN, SGD, MGDA-GN: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1
- six-head CNN, SGD, MGDA-LN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, MGDA-LGN: seed 0 on folds 3, 5; seeds 0–4 on folds 1, 2, 4
- six-head CNN, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head CNN, SGD, OSNMF-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, SGD, LS** | 0.886 [0.872, 0.900] | 0.920 [0.907, 0.932] | 0.955 [0.949, 0.960] | 0.700 · 0.703 | 0.890 · 0.949 | 0.965 · 0.997 | 0.965 · 0.973 | 0.910 · 0.991 |
| **six-head CNN, SGD, MGDA** | 0.835 [0.819, 0.851] | 0.883 [0.868, 0.898] | 0.947 [0.940, 0.953] | 0.640 · 0.643 | 0.905 · 0.959 | 0.985 · 0.999 | 0.790 · 0.938 | 0.855 · 0.954 |
| **six-head CNN, SGD, MGDA-GN** | 0.817 [0.802, 0.832] | 0.910 [0.900, 0.921] | 0.958 [0.953, 0.964] | 0.525 · 0.608 | 0.965 · 0.993 | 0.960 · 1.000 | 0.780 · 0.928 | 0.855 · 0.969 |
| **six-head CNN, SGD, MGDA-LN** | 0.865 [0.847, 0.882] | 0.883 [0.864, 0.906] | 0.949 [0.938, 0.958] | 0.670 · 0.681 | 0.955 · 0.989 | 0.985 · 0.998 | 0.845 · 0.957 | 0.870 · 0.862 |
| **six-head CNN, SGD, MGDA-LGN** | 0.877 [0.862, 0.892] | 0.956 [0.947, 0.962] | 0.981 [0.977, 0.984] | 0.570 · 0.705 | 0.955 · 0.990 | 0.980 · 0.997 | 0.945 · 0.967 | 0.935 · 0.996 |
| **six-head CNN, SGD, SVD-PGA** | 0.783 [0.770, 0.796] | 0.896 [0.884, 0.908] | 0.942 [0.934, 0.949] | 0.500 · 0.536 | 0.945 · 0.977 | 0.990 · 0.999 | 0.645 · 0.891 | 0.835 · 0.911 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.787 [0.774, 0.799] | 0.857 [0.844, 0.868] | 0.933 [0.927, 0.939] | 0.345 · 0.423 | 0.980 · 0.979 | 0.990 · 0.999 | 0.760 · 0.913 | 0.860 · 0.974 |
| **six-head CNN, SGD, UPGrad** | 0.870 [0.857, 0.883] | 0.944 [0.931, 0.956] | 0.978 [0.974, 0.982] | 0.465 · 0.636 | 0.975 · 0.995 | 0.990 · 0.998 | 0.965 · 0.976 | 0.955 · 0.980 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, SGD, LS** | 0.647 [0.630, 0.664] | 0.489 [0.472, 0.515] | 0.679 [0.663, 0.695] | 0.656 · 0.566 | 0.689 · 0.563 | 0.587 · 0.574 | 0.531 · 0.254 | 0.674 · 0.389 |
| **six-head CNN, SGD, MGDA** | 0.549 [0.530, 0.567] | 0.380 [0.368, 0.399] | 0.594 [0.581, 0.607] | 0.364 · 0.308 | 0.709 · 0.617 | 0.500 · 0.405 | 0.559 · 0.194 | 0.630 · 0.442 |
| **six-head CNN, SGD, MGDA-GN** | 0.632 [0.619, 0.645] | 0.493 [0.474, 0.518] | 0.672 [0.661, 0.683] | 0.663 · 0.587 | 0.701 · 0.618 | 0.483 · 0.447 | 0.519 · 0.229 | 0.690 · 0.466 |
| **six-head CNN, SGD, MGDA-LN** | 0.622 [0.606, 0.637] | 0.501 [0.480, 0.529] | 0.681 [0.665, 0.695] | 0.666 · 0.571 | 0.701 · 0.641 | 0.554 · 0.524 | 0.508 · 0.208 | 0.682 · 0.456 |
| **six-head CNN, SGD, MGDA-LGN** | 0.614 [0.589, 0.638] | 0.470 [0.449, 0.502] | 0.665 [0.645, 0.684] | 0.584 · 0.537 | 0.705 · 0.648 | 0.596 · 0.499 | 0.530 · 0.262 | 0.592 · 0.406 |
| **six-head CNN, SGD, SVD-PGA** | 0.630 [0.618, 0.643] | 0.492 [0.469, 0.528] | 0.688 [0.676, 0.700] | 0.666 · 0.544 | 0.652 · 0.590 | 0.532 · 0.504 | 0.523 · 0.223 | 0.688 · 0.453 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.653 [0.638, 0.668] | 0.508 [0.487, 0.531] | 0.684 [0.674, 0.694] | 0.661 · 0.573 | 0.709 · 0.623 | 0.561 · 0.514 | 0.515 · 0.244 | 0.713 · 0.422 |
| **six-head CNN, SGD, UPGrad** | 0.665 [0.650, 0.680] | 0.505 [0.489, 0.529] | 0.712 [0.702, 0.722] | 0.680 · 0.535 | 0.701 · 0.565 | 0.599 · 0.542 | 0.519 · 0.265 | 0.696 · 0.434 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, SGD, LS** | 0.601 · 0.519 | 0.469 · 0.504 | 0.475 · 0.099 |
| **six-head CNN, SGD, MGDA** | 0.440 · 0.358 | 0.510 · 0.510 | 0.536 · 0.129 |
| **six-head CNN, SGD, MGDA-GN** | 0.593 · 0.509 | 0.427 · 0.537 | 0.490 · 0.113 |
| **six-head CNN, SGD, MGDA-LN** | 0.508 · 0.493 | 0.463 · 0.556 | 0.493 · 0.085 |
| **six-head CNN, SGD, MGDA-LGN** | 0.477 · 0.464 | 0.517 · 0.512 | 0.497 · 0.105 |
| **six-head CNN, SGD, SVD-PGA** | 0.568 · 0.536 | 0.431 · 0.525 | 0.489 · 0.102 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.584 · 0.471 | 0.450 · 0.578 | 0.491 · 0.113 |
| **six-head CNN, SGD, UPGrad** | 0.608 · 0.510 | 0.446 · 0.518 | 0.493 · 0.091 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, SGD, LS** | 0.706 [0.689, 0.723] | 0.471 [0.454, 0.498] | 0.752 [0.738, 0.766] | 0.745 · 0.544 | 0.784 · 0.559 | 0.607 · 0.569 | 0.556 · 0.200 | 0.757 · 0.388 |
| **six-head CNN, SGD, MGDA** | 0.583 [0.565, 0.600] | 0.318 [0.308, 0.334] | 0.648 [0.635, 0.661] | 0.346 · 0.216 | 0.755 · 0.604 | 0.500 · 0.402 | 0.620 · 0.182 | 0.705 · 0.435 |
| **six-head CNN, SGD, MGDA-GN** | 0.695 [0.681, 0.706] | 0.467 [0.447, 0.491] | 0.727 [0.716, 0.737] | 0.762 · 0.582 | 0.742 · 0.577 | 0.548 · 0.445 | 0.565 · 0.202 | 0.765 · 0.460 |
| **six-head CNN, SGD, MGDA-LN** | 0.671 [0.656, 0.685] | 0.464 [0.440, 0.494] | 0.738 [0.723, 0.751] | 0.747 · 0.545 | 0.791 · 0.632 | 0.453 · 0.286 | 0.594 · 0.207 | 0.759 · 0.445 |
| **six-head CNN, SGD, MGDA-LGN** | 0.688 [0.666, 0.711] | 0.454 [0.431, 0.486] | 0.742 [0.726, 0.758] | 0.669 · 0.510 | 0.790 · 0.635 | 0.639 · 0.482 | 0.599 · 0.246 | 0.683 · 0.403 |
| **six-head CNN, SGD, SVD-PGA** | 0.699 [0.687, 0.710] | 0.482 [0.459, 0.517] | 0.767 [0.757, 0.776] | 0.758 · 0.532 | 0.740 · 0.582 | 0.580 · 0.500 | 0.568 · 0.207 | 0.774 · 0.450 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.721 [0.707, 0.735] | 0.498 [0.476, 0.521] | 0.765 [0.757, 0.774] | 0.750 · 0.564 | 0.799 · 0.612 | 0.604 · 0.507 | 0.562 · 0.237 | 0.798 · 0.419 |
| **six-head CNN, SGD, UPGrad** | 0.737 [0.723, 0.752] | 0.499 [0.483, 0.523] | 0.795 [0.787, 0.801] | 0.773 · 0.525 | 0.791 · 0.562 | 0.670 · 0.538 | 0.565 · 0.260 | 0.772 · 0.433 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, SGD, LS** | 0.601 · 0.519 | 0.482 · 0.005 | 0.469 · 0.504 | 0.475 · 0.099 |
| **six-head CNN, SGD, MGDA** | 0.440 · 0.358 | 0.402 · 0.005 | 0.510 · 0.510 | 0.536 · 0.129 |
| **six-head CNN, SGD, MGDA-GN** | 0.593 · 0.509 | 0.470 · 0.004 | 0.427 · 0.537 | 0.490 · 0.113 |
| **six-head CNN, SGD, MGDA-LN** | 0.508 · 0.493 | 0.432 · 0.028 | 0.463 · 0.556 | 0.493 · 0.085 |
| **six-head CNN, SGD, MGDA-LGN** | 0.477 · 0.464 | 0.478 · 0.005 | 0.517 · 0.512 | 0.497 · 0.105 |
| **six-head CNN, SGD, SVD-PGA** | 0.568 · 0.536 | 0.494 · 0.004 | 0.431 · 0.525 | 0.489 · 0.102 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.584 · 0.471 | 0.494 · 0.005 | 0.450 · 0.578 | 0.491 · 0.113 |
| **six-head CNN, SGD, UPGrad** | 0.608 · 0.510 | 0.498 · 0.005 | 0.446 · 0.518 | 0.493 · 0.091 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, SGD, LS** | 0.679 [0.665, 0.693] | 0.834 [0.824, 0.844] | 0.744 [0.731, 0.756] | 0.655 · 0.830 | 0.675 · 0.845 | 0.689 · 0.907 | 0.683 · 0.783 | 0.709 · 0.865 |
| **six-head CNN, SGD, MGDA** | 0.689 [0.679, 0.700] | 0.827 [0.814, 0.839] | 0.742 [0.730, 0.754] | 0.672 · 0.836 | 0.685 · 0.839 | 0.765 · 0.898 | 0.654 · 0.774 | 0.698 · 0.841 |
| **six-head CNN, SGD, MGDA-GN** | 0.671 [0.658, 0.685] | 0.832 [0.825, 0.841] | 0.742 [0.732, 0.753] | 0.674 · 0.805 | 0.665 · 0.832 | 0.689 · 0.893 | 0.675 · 0.796 | 0.670 · 0.868 |
| **six-head CNN, SGD, MGDA-LN** | 0.694 [0.683, 0.705] | 0.845 [0.838, 0.854] | 0.762 [0.752, 0.771] | 0.637 · 0.844 | 0.691 · 0.862 | 0.784 · 0.914 | 0.677 · 0.778 | 0.701 · 0.872 |
| **six-head CNN, SGD, MGDA-LGN** | 0.685 [0.671, 0.698] | 0.838 [0.832, 0.846] | 0.745 [0.736, 0.755] | 0.671 · 0.860 | 0.679 · 0.858 | 0.730 · 0.916 | 0.658 · 0.771 | 0.703 · 0.875 |
| **six-head CNN, SGD, SVD-PGA** | 0.677 [0.664, 0.691] | 0.829 [0.818, 0.840] | 0.742 [0.731, 0.754] | 0.648 · 0.819 | 0.691 · 0.849 | 0.686 · 0.912 | 0.648 · 0.798 | 0.720 · 0.844 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.678 [0.663, 0.692] | 0.831 [0.822, 0.841] | 0.738 [0.726, 0.750] | 0.672 · 0.827 | 0.681 · 0.857 | 0.718 · 0.891 | 0.675 · 0.785 | 0.682 · 0.830 |
| **six-head CNN, SGD, UPGrad** | 0.682 [0.669, 0.695] | 0.845 [0.836, 0.854] | 0.753 [0.743, 0.762] | 0.670 · 0.823 | 0.684 · 0.861 | 0.736 · 0.915 | 0.669 · 0.790 | 0.670 · 0.869 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.479 · 0.541 | 0.543 · 0.959 | 0.514 · 0.426 | 0.464 · 0.660 |
| **six-head CNN, SGD, MGDA** | 0.475 · 0.517 | 0.498 · 0.946 | 0.531 · 0.423 | 0.489 · 0.653 |
| **six-head CNN, SGD, MGDA-GN** | 0.469 · 0.534 | 0.537 · 0.953 | 0.508 · 0.365 | 0.489 · 0.662 |
| **six-head CNN, SGD, MGDA-LN** | 0.468 · 0.540 | 0.553 · 0.944 | 0.517 · 0.454 | 0.496 · 0.682 |
| **six-head CNN, SGD, MGDA-LGN** | 0.506 · 0.547 | 0.543 · 0.949 | 0.527 · 0.460 | 0.477 · 0.681 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.530 | 0.547 · 0.955 | 0.540 · 0.422 | 0.503 · 0.699 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.488 · 0.524 | 0.496 · 0.952 | 0.515 · 0.400 | 0.483 · 0.668 |
| **six-head CNN, SGD, UPGrad** | 0.458 · 0.521 | 0.492 · 0.959 | 0.508 · 0.403 | 0.493 · 0.682 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, SGD, LS** | 0.563 [0.546, 0.580] | 0.618 [0.598, 0.644] | 0.635 [0.617, 0.652] | 0.565 · 0.705 | 0.567 · 0.601 | 0.530 · 0.769 | 0.567 · 0.524 | 0.609 · 0.591 |
| **six-head CNN, SGD, MGDA** | 0.601 [0.587, 0.614] | 0.621 [0.604, 0.645] | 0.633 [0.618, 0.648] | 0.593 · 0.705 | 0.583 · 0.579 | 0.684 · 0.753 | 0.542 · 0.560 | 0.641 · 0.602 |
| **six-head CNN, SGD, MGDA-GN** | 0.565 [0.550, 0.580] | 0.627 [0.611, 0.649] | 0.637 [0.622, 0.653] | 0.597 · 0.713 | 0.570 · 0.652 | 0.550 · 0.733 | 0.515 · 0.574 | 0.625 · 0.630 |
| **six-head CNN, SGD, MGDA-LN** | 0.591 [0.577, 0.605] | 0.644 [0.625, 0.667] | 0.653 [0.639, 0.666] | 0.534 · 0.711 | 0.578 · 0.655 | 0.710 · 0.785 | 0.560 · 0.564 | 0.605 · 0.608 |
| **six-head CNN, SGD, MGDA-LGN** | 0.595 [0.577, 0.611] | 0.629 [0.614, 0.650] | 0.630 [0.617, 0.643] | 0.608 · 0.727 | 0.590 · 0.662 | 0.603 · 0.795 | 0.541 · 0.511 | 0.659 · 0.623 |
| **six-head CNN, SGD, SVD-PGA** | 0.565 [0.549, 0.581] | 0.634 [0.615, 0.657] | 0.636 [0.620, 0.653] | 0.565 · 0.696 | 0.578 · 0.574 | 0.529 · 0.781 | 0.487 · 0.553 | 0.689 · 0.631 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.578 [0.559, 0.596] | 0.616 [0.595, 0.642] | 0.621 [0.604, 0.638] | 0.591 · 0.700 | 0.577 · 0.578 | 0.579 · 0.721 | 0.576 · 0.547 | 0.622 · 0.576 |
| **six-head CNN, SGD, UPGrad** | 0.583 [0.567, 0.598] | 0.635 [0.621, 0.653] | 0.637 [0.624, 0.650] | 0.592 · 0.715 | 0.578 · 0.593 | 0.636 · 0.785 | 0.554 · 0.558 | 0.576 · 0.625 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, SGD, LS** | 0.479 · 0.541 | 0.514 · 0.426 | 0.464 · 0.660 |
| **six-head CNN, SGD, MGDA** | 0.475 · 0.517 | 0.531 · 0.423 | 0.489 · 0.653 |
| **six-head CNN, SGD, MGDA-GN** | 0.469 · 0.534 | 0.508 · 0.365 | 0.489 · 0.662 |
| **six-head CNN, SGD, MGDA-LN** | 0.468 · 0.540 | 0.517 · 0.454 | 0.496 · 0.682 |
| **six-head CNN, SGD, MGDA-LGN** | 0.506 · 0.547 | 0.527 · 0.460 | 0.477 · 0.681 |
| **six-head CNN, SGD, SVD-PGA** | 0.488 · 0.530 | 0.540 · 0.422 | 0.503 · 0.699 |
| **six-head CNN, SGD, OSNMF-PGA** | 0.488 · 0.524 | 0.515 · 0.400 | 0.483 · 0.668 |
| **six-head CNN, SGD, UPGrad** | 0.458 · 0.521 | 0.508 · 0.403 | 0.493 · 0.682 |
