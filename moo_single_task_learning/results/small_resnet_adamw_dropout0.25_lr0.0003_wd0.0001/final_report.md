# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.0003, weight decay 0.0001, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_dropout0.25_lr0.0003_wd0.0001`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on folds 1, 2, 3; seeds 0–4 on folds 4, 5
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); the best per task: [RESULTS.md](../../../RESULTS.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.899 [0.886, 0.912] | 0.963 [0.956, 0.969] | 0.984 [0.981, 0.987] | 0.570 · 0.623 | 0.980 · 1.000 | 0.995 · 1.000 | 0.955 · 0.987 | 0.995 · 1.000 |
| **six-head small ResNet, AdamW, MGDA** | 0.854 [0.838, 0.870] | 0.904 [0.891, 0.916] | 0.962 [0.957, 0.967] | 0.555 · 0.629 | 0.950 · 0.996 | 0.985 · 0.998 | 0.860 · 0.931 | 0.920 · 0.991 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.883 [0.868, 0.897] | 0.911 [0.899, 0.922] | 0.961 [0.955, 0.966] | 0.685 · 0.613 | 0.980 · 0.990 | 0.965 · 0.991 | 0.835 · 0.897 | 0.950 · 0.989 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.846 [0.832, 0.859] | 0.909 [0.901, 0.918] | 0.960 [0.955, 0.964] | 0.410 · 0.523 | 0.985 · 1.000 | 0.990 · 0.999 | 0.960 · 0.987 | 0.885 · 0.988 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.797 [0.783, 0.811] | 0.901 [0.889, 0.913] | 0.950 [0.942, 0.957] | 0.515 · 0.651 | 0.880 · 0.937 | 0.944 · 0.989 | 0.740 · 0.892 | 0.905 · 0.995 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.625 [0.604, 0.647] | 0.475 [0.454, 0.501] | 0.668 [0.651, 0.684] | 0.606 · 0.552 | 0.693 · 0.623 | 0.615 · 0.480 | 0.533 · 0.224 | 0.706 · 0.404 |
| **six-head small ResNet, AdamW, MGDA** | 0.567 [0.542, 0.589] | 0.455 [0.432, 0.482] | 0.619 [0.599, 0.637] | 0.499 · 0.438 | 0.668 · 0.626 | 0.522 · 0.479 | 0.548 · 0.240 | 0.656 · 0.450 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.624 [0.604, 0.643] | 0.475 [0.456, 0.502] | 0.656 [0.636, 0.676] | 0.488 · 0.448 | 0.651 · 0.614 | 0.625 · 0.529 | 0.567 · 0.221 | 0.695 · 0.398 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.595 [0.573, 0.617] | 0.459 [0.441, 0.485] | 0.649 [0.631, 0.666] | 0.582 · 0.484 | 0.686 · 0.627 | 0.502 · 0.422 | 0.482 · 0.202 | 0.706 · 0.451 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.573 [0.552, 0.594] | 0.399 [0.376, 0.433] | 0.588 [0.567, 0.608] | 0.527 · 0.425 | 0.693 · 0.652 | 0.585 · 0.544 | 0.529 · 0.192 | 0.514 · 0.343 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.464 · 0.406 | 0.454 · 0.536 | 0.576 · 0.162 |
| **six-head small ResNet, AdamW, MGDA** | 0.484 · 0.403 | 0.411 · 0.529 | 0.514 · 0.143 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.497 · 0.448 | 0.524 · 0.560 | 0.561 · 0.148 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.472 · 0.413 | 0.428 · 0.512 | 0.496 · 0.108 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.465 · 0.370 | 0.541 · 0.516 | 0.444 · 0.112 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.687 [0.666, 0.708] | 0.444 [0.421, 0.470] | 0.733 [0.718, 0.747] | 0.666 · 0.530 | 0.783 · 0.608 | 0.658 · 0.444 | 0.627 · 0.209 | 0.722 · 0.345 |
| **six-head small ResNet, AdamW, MGDA** | 0.597 [0.572, 0.621] | 0.400 [0.375, 0.434] | 0.682 [0.664, 0.699] | 0.497 · 0.338 | 0.747 · 0.623 | 0.547 · 0.469 | 0.617 · 0.232 | 0.633 · 0.368 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.691 [0.672, 0.708] | 0.431 [0.411, 0.458] | 0.712 [0.697, 0.727] | 0.483 · 0.359 | 0.771 · 0.612 | 0.697 · 0.519 | 0.641 · 0.212 | 0.778 · 0.395 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.639 [0.617, 0.659] | 0.405 [0.388, 0.432] | 0.689 [0.674, 0.704] | 0.556 · 0.394 | 0.709 · 0.567 | 0.548 · 0.416 | 0.571 · 0.191 | 0.780 · 0.447 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.633 [0.613, 0.653] | 0.362 [0.340, 0.396] | 0.659 [0.641, 0.677] | 0.586 · 0.365 | 0.776 · 0.633 | 0.591 · 0.524 | 0.590 · 0.172 | 0.603 · 0.337 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.464 · 0.406 | 0.436 · 0.005 | 0.454 · 0.536 | 0.576 · 0.162 |
| **six-head small ResNet, AdamW, MGDA** | 0.484 · 0.403 | 0.414 · 0.005 | 0.411 · 0.529 | 0.514 · 0.143 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.497 · 0.448 | 0.400 · 0.005 | 0.524 · 0.560 | 0.561 · 0.148 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.472 · 0.413 | 0.376 · 0.004 | 0.428 · 0.512 | 0.496 · 0.108 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.465 · 0.370 | 0.412 · 0.005 | 0.541 · 0.516 | 0.444 · 0.112 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.683 [0.669, 0.697] | 0.833 [0.824, 0.842] | 0.737 [0.725, 0.748] | 0.681 · 0.839 | 0.669 · 0.852 | 0.710 · 0.892 | 0.646 · 0.779 | 0.717 · 0.864 |
| **six-head small ResNet, AdamW, MGDA** | 0.667 [0.651, 0.681] | 0.824 [0.815, 0.834] | 0.727 [0.715, 0.740] | 0.590 · 0.831 | 0.688 · 0.860 | 0.649 · 0.863 | 0.679 · 0.770 | 0.694 · 0.848 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.668 [0.649, 0.688] | 0.828 [0.819, 0.838] | 0.732 [0.719, 0.744] | 0.655 · 0.819 | 0.665 · 0.825 | 0.697 · 0.883 | 0.633 · 0.793 | 0.702 · 0.878 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.677 [0.661, 0.694] | 0.825 [0.816, 0.835] | 0.736 [0.723, 0.748] | 0.671 · 0.828 | 0.638 · 0.806 | 0.748 · 0.906 | 0.654 · 0.780 | 0.699 · 0.879 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.686 [0.671, 0.701] | 0.843 [0.834, 0.853] | 0.748 [0.734, 0.762] | 0.657 · 0.842 | 0.686 · 0.874 | 0.686 · 0.849 | 0.673 · 0.769 | 0.725 · 0.874 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.484 · 0.522 | 0.549 · 0.958 | 0.523 · 0.375 | 0.456 · 0.702 |
| **six-head small ResNet, AdamW, MGDA** | 0.504 · 0.523 | 0.492 · 0.943 | 0.499 · 0.398 | 0.467 · 0.708 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.518 · 0.542 | 0.527 · 0.953 | 0.520 · 0.370 | 0.493 · 0.689 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.499 · 0.525 | 0.533 · 0.951 | 0.533 · 0.452 | 0.494 · 0.715 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.521 · 0.574 | 0.541 · 0.954 | 0.530 · 0.409 | 0.463 · 0.685 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.575 [0.558, 0.592] | 0.636 [0.622, 0.654] | 0.620 [0.603, 0.635] | 0.602 · 0.698 | 0.584 · 0.662 | 0.567 · 0.726 | 0.513 · 0.532 | 0.614 · 0.604 |
| **six-head small ResNet, AdamW, MGDA** | 0.580 [0.561, 0.597] | 0.629 [0.608, 0.653] | 0.611 [0.594, 0.627] | 0.569 · 0.719 | 0.584 · 0.638 | 0.507 · 0.620 | 0.568 · 0.542 | 0.622 · 0.641 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.588 [0.566, 0.610] | 0.625 [0.604, 0.650] | 0.624 [0.607, 0.641] | 0.642 · 0.736 | 0.572 · 0.588 | 0.567 · 0.720 | 0.514 · 0.544 | 0.649 · 0.646 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.602 [0.582, 0.623] | 0.649 [0.630, 0.671] | 0.641 [0.626, 0.659] | 0.622 · 0.735 | 0.579 · 0.664 | 0.649 · 0.773 | 0.542 · 0.542 | 0.652 · 0.657 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.580 [0.561, 0.597] | 0.638 [0.614, 0.665] | 0.632 [0.611, 0.653] | 0.593 · 0.731 | 0.579 · 0.669 | 0.524 · 0.696 | 0.567 · 0.551 | 0.629 · 0.628 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.484 · 0.522 | 0.523 · 0.375 | 0.456 · 0.702 |
| **six-head small ResNet, AdamW, MGDA** | 0.504 · 0.523 | 0.499 · 0.398 | 0.467 · 0.708 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.518 · 0.542 | 0.520 · 0.370 | 0.493 · 0.689 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.499 · 0.525 | 0.533 · 0.452 | 0.494 · 0.715 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.521 · 0.574 | 0.530 · 0.409 | 0.463 · 0.685 |
