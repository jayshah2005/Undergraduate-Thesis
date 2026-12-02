# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_wd0.0001`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on fold 1; seeds 0–4 on folds 2, 3, 4, 5
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); the best per task: [RESULTS.md](../../../RESULTS.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.888 [0.872, 0.903] | 0.965 [0.956, 0.974] | 0.987 [0.983, 0.990] | 0.565 · 0.743 | 0.985 · 0.999 | 0.975 · 0.997 | 0.975 · 0.991 | 0.940 · 0.979 |
| **six-head small ResNet, AdamW, MGDA** | 0.855 [0.836, 0.873] | 0.892 [0.874, 0.911] | 0.946 [0.937, 0.955] | 0.655 · 0.732 | 0.920 · 0.953 | 0.960 · 0.992 | 0.865 · 0.943 | 0.875 · 0.990 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.864 [0.854, 0.874] | 0.887 [0.879, 0.895] | 0.933 [0.928, 0.937] | 0.530 · 0.584 | 0.980 · 0.997 | 0.990 · 1.000 | 0.985 · 0.977 | 0.835 · 0.940 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.780 [0.765, 0.793] | 0.866 [0.852, 0.879] | 0.936 [0.928, 0.943] | 0.515 · 0.470 | 0.805 · 0.936 | 0.965 · 0.983 | 0.745 · 0.945 | 0.870 · 0.993 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.841 [0.823, 0.860] | 0.898 [0.881, 0.914] | 0.953 [0.945, 0.961] | 0.770 · 0.847 | 0.950 · 0.980 | 0.985 · 0.987 | 0.880 · 0.947 | 0.620 · 0.787 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.583 [0.567, 0.597] | 0.480 [0.462, 0.501] | 0.655 [0.643, 0.667] | 0.513 · 0.543 | 0.701 · 0.616 | 0.500 · 0.591 | 0.537 · 0.239 | 0.688 · 0.418 |
| **six-head small ResNet, AdamW, MGDA** | 0.602 [0.581, 0.621] | 0.445 [0.417, 0.475] | 0.631 [0.611, 0.649] | 0.680 · 0.551 | 0.672 · 0.587 | 0.500 · 0.406 | 0.558 · 0.276 | 0.664 · 0.459 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.627 [0.615, 0.639] | 0.506 [0.492, 0.525] | 0.697 [0.688, 0.706] | 0.680 · 0.581 | 0.709 · 0.613 | 0.498 · 0.565 | 0.555 · 0.238 | 0.700 · 0.411 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.600 [0.578, 0.621] | 0.471 [0.448, 0.503] | 0.659 [0.643, 0.675] | 0.493 · 0.498 | 0.697 · 0.571 | 0.544 · 0.529 | 0.522 · 0.348 | 0.675 · 0.335 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.564 [0.546, 0.581] | 0.409 [0.389, 0.438] | 0.587 [0.571, 0.604] | 0.509 · 0.458 | 0.560 · 0.648 | 0.532 · 0.531 | 0.542 · 0.290 | 0.633 · 0.415 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.485 · 0.425 | 0.431 · 0.547 | 0.495 · 0.115 |
| **six-head small ResNet, AdamW, MGDA** | 0.520 · 0.466 | 0.450 · 0.477 | 0.491 · 0.124 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.547 · 0.490 | 0.439 · 0.543 | 0.493 · 0.128 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.520 · 0.454 | 0.473 · 0.528 | 0.543 · 0.141 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.498 · 0.404 | 0.444 · 0.473 | 0.519 · 0.106 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.643 [0.628, 0.657] | 0.444 [0.425, 0.466] | 0.714 [0.703, 0.725] | 0.625 · 0.523 | 0.791 · 0.606 | 0.500 · 0.556 | 0.630 · 0.233 | 0.696 · 0.338 |
| **six-head small ResNet, AdamW, MGDA** | 0.645 [0.625, 0.664] | 0.389 [0.363, 0.418] | 0.690 [0.672, 0.707] | 0.735 · 0.540 | 0.682 · 0.431 | 0.500 · 0.404 | 0.645 · 0.267 | 0.711 · 0.445 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.696 [0.686, 0.706] | 0.486 [0.471, 0.504] | 0.759 [0.750, 0.768] | 0.769 · 0.571 | 0.799 · 0.603 | 0.502 · 0.560 | 0.632 · 0.222 | 0.781 · 0.407 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.669 [0.649, 0.690] | 0.453 [0.429, 0.484] | 0.732 [0.717, 0.746] | 0.642 · 0.488 | 0.777 · 0.565 | 0.561 · 0.507 | 0.564 · 0.324 | 0.754 · 0.333 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.605 [0.587, 0.622] | 0.352 [0.330, 0.380] | 0.631 [0.615, 0.647] | 0.503 · 0.405 | 0.612 · 0.478 | 0.538 · 0.496 | 0.633 · 0.277 | 0.694 · 0.391 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.485 · 0.425 | 0.434 · 0.006 | 0.431 · 0.547 | 0.495 · 0.115 |
| **six-head small ResNet, AdamW, MGDA** | 0.520 · 0.466 | 0.450 · 0.004 | 0.450 · 0.477 | 0.491 · 0.124 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.547 · 0.490 | 0.496 · 0.004 | 0.439 · 0.543 | 0.493 · 0.128 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.520 · 0.454 | 0.462 · 0.008 | 0.473 · 0.528 | 0.543 · 0.141 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.498 · 0.404 | 0.339 · 0.005 | 0.444 · 0.473 | 0.519 · 0.106 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.699 [0.685, 0.713] | 0.851 [0.843, 0.858] | 0.759 [0.749, 0.769] | 0.641 · 0.886 | 0.680 · 0.879 | 0.742 · 0.906 | 0.692 · 0.786 | 0.736 · 0.873 |
| **six-head small ResNet, AdamW, MGDA** | 0.656 [0.638, 0.673] | 0.824 [0.816, 0.833] | 0.716 [0.702, 0.729] | 0.661 · 0.860 | 0.685 · 0.856 | 0.742 · 0.902 | 0.673 · 0.784 | 0.579 · 0.850 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.682 [0.668, 0.696] | 0.834 [0.823, 0.845] | 0.748 [0.737, 0.759] | 0.563 · 0.802 | 0.692 · 0.864 | 0.751 · 0.909 | 0.658 · 0.796 | 0.700 · 0.872 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.683 [0.669, 0.697] | 0.836 [0.826, 0.846] | 0.745 [0.731, 0.758] | 0.635 · 0.802 | 0.638 · 0.857 | 0.779 · 0.900 | 0.675 · 0.789 | 0.705 · 0.874 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.671 [0.653, 0.689] | 0.830 [0.819, 0.842] | 0.739 [0.723, 0.754] | 0.653 · 0.866 | 0.649 · 0.836 | 0.727 · 0.920 | 0.677 · 0.777 | 0.688 · 0.774 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.506 · 0.570 | 0.496 · 0.953 | 0.504 · 0.384 | 0.523 · 0.707 |
| **six-head small ResNet, AdamW, MGDA** | 0.491 · 0.519 | 0.496 · 0.953 | 0.458 · 0.327 | 0.508 · 0.690 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.523 · 0.546 | 0.592 · 0.953 | 0.512 · 0.432 | 0.523 · 0.699 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.483 · 0.565 | 0.496 · 0.941 | 0.513 · 0.365 | 0.530 · 0.716 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.477 · 0.546 | 0.570 · 0.954 | 0.524 · 0.410 | 0.496 · 0.700 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.601 [0.585, 0.619] | 0.648 [0.627, 0.670] | 0.643 [0.628, 0.658] | 0.568 · 0.748 | 0.571 · 0.678 | 0.627 · 0.793 | 0.588 · 0.545 | 0.652 · 0.614 |
| **six-head small ResNet, AdamW, MGDA** | 0.551 [0.528, 0.573] | 0.603 [0.580, 0.628] | 0.586 [0.564, 0.606] | 0.554 · 0.735 | 0.583 · 0.610 | 0.646 · 0.759 | 0.539 · 0.528 | 0.521 · 0.597 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.598 [0.580, 0.614] | 0.646 [0.627, 0.669] | 0.647 [0.632, 0.661] | 0.544 · 0.739 | 0.590 · 0.649 | 0.644 · 0.782 | 0.495 · 0.540 | 0.640 · 0.570 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.599 [0.582, 0.617] | 0.643 [0.618, 0.671] | 0.633 [0.613, 0.652] | 0.547 · 0.703 | 0.596 · 0.686 | 0.693 · 0.812 | 0.546 · 0.544 | 0.646 · 0.576 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.576 [0.554, 0.595] | 0.637 [0.615, 0.662] | 0.639 [0.618, 0.659] | 0.558 · 0.729 | 0.582 · 0.623 | 0.607 · 0.792 | 0.560 · 0.569 | 0.628 · 0.658 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.506 · 0.570 | 0.504 · 0.384 | 0.523 · 0.707 |
| **six-head small ResNet, AdamW, MGDA** | 0.491 · 0.519 | 0.458 · 0.327 | 0.508 · 0.690 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.523 · 0.546 | 0.512 · 0.432 | 0.523 · 0.699 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.483 · 0.565 | 0.513 · 0.365 | 0.530 · 0.716 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.477 · 0.546 | 0.524 · 0.410 | 0.496 · 0.700 |
