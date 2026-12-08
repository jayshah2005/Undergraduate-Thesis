# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.01, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_dropout0.25`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, AdamW, MGDA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on folds 1, 2, 5; seeds 0–4 on folds 3, 4
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, UPGrad: seed 0 on folds 2, 3, 4, 5; seeds 0–4 on fold 1

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.869 [0.853, 0.885] | 0.955 [0.948, 0.962] | 0.980 [0.976, 0.984] | 0.480 · 0.654 | 0.970 · 0.999 | 0.969 · 1.000 | 0.980 · 0.987 | 0.945 · 0.999 |
| **six-head small ResNet, AdamW, MGDA** | 0.830 [0.813, 0.847] | 0.897 [0.884, 0.910] | 0.952 [0.946, 0.958] | 0.505 · 0.618 | 0.935 · 0.960 | 0.885 · 0.958 | 0.895 · 0.992 | 0.930 · 0.983 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.685 [0.665, 0.704] | 0.824 [0.809, 0.839] | 0.914 [0.906, 0.922] | 0.335 · 0.379 | 0.725 · 0.939 | 0.990 · 0.992 | 0.795 · 0.928 | 0.580 · 0.856 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.868 [0.851, 0.884] | 0.904 [0.889, 0.919] | 0.957 [0.949, 0.964] | 0.615 · 0.662 | 0.970 · 0.984 | 0.985 · 1.000 | 0.930 · 0.963 | 0.840 · 0.955 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.758 [0.741, 0.775] | 0.828 [0.812, 0.845] | 0.912 [0.903, 0.919] | 0.435 · 0.531 | 0.905 · 0.968 | 0.985 · 0.998 | 0.645 · 0.841 | 0.820 · 0.903 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.743 [0.729, 0.757] | 0.900 [0.890, 0.911] | 0.951 [0.943, 0.957] | 0.510 · 0.591 | 0.985 · 0.993 | 0.980 · 0.987 | 0.700 · 0.869 | 0.540 · 0.809 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.742 [0.727, 0.757] | 0.869 [0.859, 0.880] | 0.934 [0.928, 0.941] | 0.455 · 0.553 | 0.990 · 0.994 | 0.955 · 0.991 | 0.595 · 0.851 | 0.715 · 0.899 |
| **six-head small ResNet, AdamW, UPGrad** | 0.915 [0.904, 0.925] | 0.976 [0.972, 0.979] | 0.990 [0.988, 0.991] | 0.650 · 0.724 | 0.980 · 0.999 | 0.990 · 1.000 | 0.985 · 0.997 | 0.970 · 1.000 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.601 [0.584, 0.617] | 0.500 [0.475, 0.528] | 0.645 [0.631, 0.659] | 0.566 · 0.531 | 0.686 · 0.646 | 0.509 · 0.486 | 0.470 · 0.237 | 0.713 · 0.445 |
| **six-head small ResNet, AdamW, MGDA** | 0.582 [0.562, 0.601] | 0.420 [0.397, 0.449] | 0.609 [0.592, 0.627] | 0.474 · 0.461 | 0.707 · 0.540 | 0.487 · 0.465 | 0.472 · 0.231 | 0.686 · 0.430 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.634 [0.617, 0.650] | 0.513 [0.498, 0.537] | 0.695 [0.680, 0.709] | 0.674 · 0.564 | 0.691 · 0.623 | 0.517 · 0.477 | 0.558 · 0.252 | 0.708 · 0.440 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.608 [0.592, 0.624] | 0.460 [0.443, 0.483] | 0.662 [0.649, 0.674] | 0.686 · 0.563 | 0.687 · 0.617 | 0.493 · 0.471 | 0.539 · 0.269 | 0.658 · 0.453 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.607 [0.595, 0.619] | 0.483 [0.455, 0.514] | 0.639 [0.623, 0.655] | 0.500 · 0.456 | 0.668 · 0.650 | 0.500 · 0.390 | 0.492 · 0.205 | 0.657 · 0.420 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.579 [0.566, 0.591] | 0.480 [0.459, 0.509] | 0.655 [0.643, 0.666] | 0.519 · 0.577 | 0.674 · 0.630 | 0.521 · 0.460 | 0.503 · 0.221 | 0.675 · 0.442 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.621 [0.609, 0.633] | 0.462 [0.444, 0.489] | 0.655 [0.640, 0.671] | 0.651 · 0.583 | 0.664 · 0.591 | 0.512 · 0.471 | 0.567 · 0.304 | 0.704 · 0.416 |
| **six-head small ResNet, AdamW, UPGrad** | 0.613 [0.597, 0.629] | 0.481 [0.451, 0.522] | 0.661 [0.644, 0.677] | 0.672 · 0.579 | 0.705 · 0.650 | 0.535 · 0.423 | 0.533 · 0.199 | 0.651 · 0.409 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.517 · 0.490 | 0.443 · 0.580 | 0.544 · 0.119 |
| **six-head small ResNet, AdamW, MGDA** | 0.459 · 0.362 | 0.515 · 0.496 | 0.516 · 0.127 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.492 · 0.523 | 0.507 · 0.571 | 0.501 · 0.125 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.516 · 0.491 | 0.431 · 0.486 | 0.504 · 0.119 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.572 · 0.518 | 0.538 · 0.558 | 0.553 · 0.130 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.505 · 0.584 | 0.440 · 0.516 | 0.480 · 0.099 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.509 · 0.520 | 0.498 · 0.489 | 0.481 · 0.116 |
| **six-head small ResNet, AdamW, UPGrad** | 0.529 · 0.519 | 0.427 · 0.567 | 0.469 · 0.099 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.657 [0.641, 0.672] | 0.473 [0.447, 0.501] | 0.706 [0.693, 0.719] | 0.705 · 0.524 | 0.670 · 0.628 | 0.517 · 0.483 | 0.546 · 0.235 | 0.788 · 0.439 |
| **six-head small ResNet, AdamW, MGDA** | 0.648 [0.631, 0.666] | 0.398 [0.376, 0.429] | 0.697 [0.682, 0.713] | 0.599 · 0.438 | 0.776 · 0.523 | 0.503 · 0.464 | 0.524 · 0.223 | 0.772 · 0.426 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.679 [0.663, 0.695] | 0.417 [0.400, 0.442] | 0.713 [0.698, 0.729] | 0.755 · 0.549 | 0.766 · 0.616 | 0.428 · 0.250 | 0.629 · 0.237 | 0.795 · 0.436 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.669 [0.654, 0.684] | 0.442 [0.426, 0.465] | 0.737 [0.725, 0.747] | 0.773 · 0.556 | 0.771 · 0.604 | 0.498 · 0.463 | 0.621 · 0.255 | 0.701 · 0.440 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.627 [0.615, 0.639] | 0.373 [0.352, 0.404] | 0.668 [0.652, 0.683] | 0.500 · 0.382 | 0.689 · 0.424 | 0.500 · 0.378 | 0.494 · 0.194 | 0.759 · 0.420 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.622 [0.610, 0.633] | 0.361 [0.352, 0.377] | 0.682 [0.671, 0.693] | 0.597 · 0.564 | 0.604 · 0.303 | 0.523 · 0.428 | 0.598 · 0.214 | 0.769 · 0.441 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.637 [0.625, 0.650] | 0.399 [0.380, 0.425] | 0.681 [0.666, 0.696] | 0.685 · 0.541 | 0.715 · 0.581 | 0.514 · 0.461 | 0.641 · 0.297 | 0.631 · 0.349 |
| **six-head small ResNet, AdamW, UPGrad** | 0.688 [0.673, 0.702] | 0.468 [0.438, 0.509] | 0.744 [0.732, 0.756] | 0.765 · 0.575 | 0.757 · 0.632 | 0.561 · 0.421 | 0.627 · 0.199 | 0.744 · 0.408 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.517 · 0.490 | 0.428 · 0.004 | 0.443 · 0.580 | 0.544 · 0.119 |
| **six-head small ResNet, AdamW, MGDA** | 0.459 · 0.362 | 0.478 · 0.005 | 0.515 · 0.496 | 0.516 · 0.127 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.492 · 0.523 | 0.908 · 0.062 | 0.507 · 0.571 | 0.501 · 0.125 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.516 · 0.491 | 0.468 · 0.005 | 0.431 · 0.486 | 0.504 · 0.119 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.572 · 0.518 | 0.363 · 0.004 | 0.538 · 0.558 | 0.553 · 0.130 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.505 · 0.584 | 0.351 · 0.008 | 0.440 · 0.516 | 0.480 · 0.099 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.509 · 0.520 | 0.327 · 0.004 | 0.498 · 0.489 | 0.481 · 0.116 |
| **six-head small ResNet, AdamW, UPGrad** | 0.529 · 0.519 | 0.480 · 0.005 | 0.427 · 0.567 | 0.469 · 0.099 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.694 [0.682, 0.706] | 0.846 [0.838, 0.855] | 0.756 [0.746, 0.765] | 0.672 · 0.847 | 0.699 · 0.878 | 0.768 · 0.871 | 0.669 · 0.776 | 0.695 · 0.872 |
| **six-head small ResNet, AdamW, MGDA** | 0.633 [0.612, 0.655] | 0.831 [0.820, 0.842] | 0.715 [0.699, 0.732] | 0.659 · 0.842 | 0.595 · 0.811 | 0.737 · 0.898 | 0.633 · 0.776 | 0.584 · 0.854 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.690 [0.676, 0.703] | 0.837 [0.829, 0.846] | 0.747 [0.734, 0.759] | 0.644 · 0.854 | 0.690 · 0.840 | 0.738 · 0.893 | 0.662 · 0.811 | 0.719 · 0.842 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.677 [0.661, 0.693] | 0.841 [0.833, 0.850] | 0.732 [0.720, 0.744] | 0.667 · 0.858 | 0.665 · 0.845 | 0.694 · 0.900 | 0.690 · 0.795 | 0.683 · 0.849 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.671 [0.652, 0.688] | 0.826 [0.815, 0.836] | 0.723 [0.708, 0.738] | 0.637 · 0.870 | 0.655 · 0.840 | 0.723 · 0.863 | 0.673 · 0.774 | 0.703 · 0.861 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.694 [0.681, 0.706] | 0.833 [0.823, 0.842] | 0.741 [0.729, 0.751] | 0.656 · 0.847 | 0.672 · 0.866 | 0.763 · 0.905 | 0.673 · 0.804 | 0.727 · 0.773 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.672 [0.656, 0.687] | 0.829 [0.818, 0.840] | 0.730 [0.716, 0.743] | 0.625 · 0.820 | 0.689 · 0.834 | 0.701 · 0.899 | 0.644 · 0.800 | 0.702 · 0.855 |
| **six-head small ResNet, AdamW, UPGrad** | 0.697 [0.683, 0.710] | 0.844 [0.837, 0.852] | 0.759 [0.748, 0.768] | 0.668 · 0.858 | 0.694 · 0.861 | 0.740 · 0.886 | 0.675 · 0.782 | 0.712 · 0.877 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.484 · 0.536 | 0.549 · 0.944 | 0.496 · 0.326 | 0.522 · 0.738 |
| **six-head small ResNet, AdamW, MGDA** | 0.462 · 0.540 | 0.510 · 0.971 | 0.506 · 0.419 | 0.523 · 0.695 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.510 · 0.592 | 0.539 · 0.958 | 0.517 · 0.428 | 0.487 · 0.669 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.476 · 0.522 | 0.541 · 0.969 | 0.516 · 0.384 | 0.488 · 0.707 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.491 · 0.517 | 0.520 · 0.944 | 0.517 · 0.421 | 0.519 · 0.717 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.493 · 0.547 | 0.498 · 0.959 | 0.520 · 0.344 | 0.488 · 0.681 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.496 · 0.553 | 0.541 · 0.963 | 0.519 · 0.368 | 0.449 · 0.693 |
| **six-head small ResNet, AdamW, UPGrad** | 0.502 · 0.571 | 0.496 · 0.939 | 0.513 · 0.386 | 0.501 · 0.701 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.603 [0.589, 0.618] | 0.662 [0.645, 0.684] | 0.645 [0.632, 0.659] | 0.587 · 0.732 | 0.597 · 0.686 | 0.680 · 0.788 | 0.562 · 0.556 | 0.632 · 0.598 |
| **six-head small ResNet, AdamW, MGDA** | 0.558 [0.533, 0.585] | 0.620 [0.593, 0.650] | 0.605 [0.583, 0.627] | 0.581 · 0.714 | 0.585 · 0.686 | 0.635 · 0.730 | 0.507 · 0.523 | 0.539 · 0.547 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.584 [0.565, 0.602] | 0.635 [0.620, 0.656] | 0.642 [0.623, 0.661] | 0.561 · 0.756 | 0.600 · 0.615 | 0.615 · 0.805 | 0.562 · 0.562 | 0.574 · 0.553 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.561 [0.542, 0.580] | 0.621 [0.598, 0.647] | 0.605 [0.588, 0.624] | 0.587 · 0.734 | 0.550 · 0.611 | 0.542 · 0.744 | 0.558 · 0.557 | 0.586 · 0.577 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.573 [0.552, 0.594] | 0.632 [0.607, 0.662] | 0.605 [0.583, 0.625] | 0.564 · 0.749 | 0.562 · 0.604 | 0.620 · 0.732 | 0.537 · 0.528 | 0.637 · 0.586 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.601 [0.585, 0.618] | 0.633 [0.611, 0.659] | 0.635 [0.621, 0.650] | 0.566 · 0.725 | 0.559 · 0.626 | 0.693 · 0.830 | 0.561 · 0.550 | 0.661 · 0.624 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.574 [0.555, 0.593] | 0.632 [0.608, 0.658] | 0.622 [0.603, 0.641] | 0.556 · 0.708 | 0.595 · 0.664 | 0.561 · 0.812 | 0.521 · 0.521 | 0.642 · 0.654 |
| **six-head small ResNet, AdamW, UPGrad** | 0.599 [0.581, 0.617] | 0.651 [0.632, 0.674] | 0.647 [0.632, 0.662] | 0.588 · 0.717 | 0.606 · 0.668 | 0.631 · 0.760 | 0.568 · 0.547 | 0.606 · 0.622 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.484 · 0.536 | 0.496 · 0.326 | 0.522 · 0.738 |
| **six-head small ResNet, AdamW, MGDA** | 0.462 · 0.540 | 0.506 · 0.419 | 0.523 · 0.695 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.510 · 0.592 | 0.517 · 0.428 | 0.487 · 0.669 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.476 · 0.522 | 0.516 · 0.384 | 0.488 · 0.707 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.491 · 0.517 | 0.517 · 0.421 | 0.519 · 0.717 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.493 · 0.547 | 0.520 · 0.344 | 0.488 · 0.681 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.496 · 0.553 | 0.519 · 0.368 | 0.449 · 0.693 |
| **six-head small ResNet, AdamW, UPGrad** | 0.502 · 0.571 | 0.513 · 0.386 | 0.501 · 0.701 |
