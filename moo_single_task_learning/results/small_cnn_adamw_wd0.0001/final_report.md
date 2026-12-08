# Six-head CNN (MOO): CNN, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.0001, dropout 0.5 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_cnn_adamw_wd0.0001`.

**What finished.**

- six-head CNN, AdamW, LS: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, MGDA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head CNN, AdamW, MGDA-GN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head CNN, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head CNN, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head CNN, AdamW, SVD-PGA: seed 0 on folds 1, 3, 5; seeds 0–4 on folds 2, 4
- six-head CNN, AdamW, OSNMF-PGA: seed 0 on all 5 folds
- six-head CNN, AdamW, UPGrad: seed 0 on folds 2, 4, 5; seeds 0–4 on folds 1, 3

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head CNN, AdamW, LS** | 0.910 [0.899, 0.921] | 0.958 [0.953, 0.964] | 0.980 [0.978, 0.983] | 0.705 · 0.630 | 0.975 · 0.997 | 0.990 · 1.000 | 0.925 · 0.978 | 0.955 · 0.998 |
| **six-head CNN, AdamW, MGDA** | 0.877 [0.859, 0.894] | 0.916 [0.900, 0.930] | 0.965 [0.958, 0.971] | 0.625 · 0.664 | 0.960 · 0.998 | 0.970 · 0.985 | 0.925 · 0.943 | 0.905 · 0.987 |
| **six-head CNN, AdamW, MGDA-GN** | 0.762 [0.746, 0.779] | 0.866 [0.850, 0.881] | 0.929 [0.921, 0.936] | 0.370 · 0.435 | 0.990 · 1.000 | 0.796 · 0.934 | 0.955 · 0.971 | 0.700 · 0.908 |
| **six-head CNN, AdamW, MGDA-LN** | 0.804 [0.788, 0.820] | 0.905 [0.890, 0.919] | 0.955 [0.948, 0.962] | 0.545 · 0.671 | 0.970 · 0.990 | 0.975 · 0.984 | 0.885 · 0.963 | 0.645 · 0.763 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.802 [0.784, 0.820] | 0.908 [0.894, 0.922] | 0.955 [0.948, 0.962] | 0.455 · 0.674 | 0.925 · 0.993 | 0.920 · 0.963 | 0.900 · 0.959 | 0.810 · 0.911 |
| **six-head CNN, AdamW, SVD-PGA** | 0.800 [0.788, 0.811] | 0.862 [0.851, 0.873] | 0.937 [0.931, 0.943] | 0.585 · 0.654 | 0.975 · 0.995 | 0.969 · 0.992 | 0.970 · 0.995 | 0.500 · 0.566 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.785 [0.770, 0.800] | 0.878 [0.863, 0.894] | 0.939 [0.930, 0.947] | 0.505 · 0.414 | 0.910 · 0.976 | 0.929 · 0.971 | 0.960 · 0.983 | 0.620 · 0.877 |
| **six-head CNN, AdamW, UPGrad** | 0.867 [0.854, 0.881] | 0.948 [0.940, 0.955] | 0.978 [0.974, 0.981] | 0.635 · 0.686 | 0.985 · 0.999 | 0.995 · 1.000 | 0.885 · 0.982 | 0.835 · 0.955 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head CNN, AdamW, LS** | 0.661 [0.645, 0.677] | 0.501 [0.477, 0.528] | 0.707 [0.692, 0.721] | 0.562 · 0.557 | 0.701 · 0.624 | 0.695 · 0.613 | 0.531 · 0.235 | 0.705 · 0.443 |
| **six-head CNN, AdamW, MGDA** | 0.589 [0.571, 0.606] | 0.438 [0.419, 0.463] | 0.636 [0.622, 0.649] | 0.577 · 0.487 | 0.701 · 0.602 | 0.537 · 0.451 | 0.525 · 0.220 | 0.670 · 0.447 |
| **six-head CNN, AdamW, MGDA-GN** | 0.649 [0.630, 0.668] | 0.505 [0.486, 0.534] | 0.698 [0.683, 0.713] | 0.684 · 0.545 | 0.693 · 0.606 | 0.615 · 0.538 | 0.541 · 0.218 | 0.673 · 0.437 |
| **six-head CNN, AdamW, MGDA-LN** | 0.627 [0.610, 0.644] | 0.449 [0.430, 0.473] | 0.644 [0.630, 0.657] | 0.653 · 0.562 | 0.703 · 0.634 | 0.500 · 0.394 | 0.548 · 0.222 | 0.687 · 0.416 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.612 [0.589, 0.633] | 0.414 [0.396, 0.438] | 0.605 [0.585, 0.625] | 0.511 · 0.449 | 0.709 · 0.557 | 0.544 · 0.390 | 0.569 · 0.305 | 0.609 · 0.439 |
| **six-head CNN, AdamW, SVD-PGA** | 0.605 [0.588, 0.622] | 0.466 [0.440, 0.499] | 0.645 [0.628, 0.663] | 0.602 · 0.541 | 0.709 · 0.633 | 0.505 · 0.385 | 0.537 · 0.222 | 0.687 · 0.519 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.659 [0.636, 0.682] | 0.528 [0.502, 0.559] | 0.710 [0.692, 0.727] | 0.700 · 0.602 | 0.703 · 0.605 | 0.562 · 0.524 | 0.531 · 0.276 | 0.682 · 0.465 |
| **six-head CNN, AdamW, UPGrad** | 0.616 [0.600, 0.632] | 0.479 [0.457, 0.506] | 0.664 [0.652, 0.675] | 0.669 · 0.583 | 0.709 · 0.584 | 0.514 · 0.483 | 0.570 · 0.239 | 0.617 · 0.404 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head CNN, AdamW, LS** | 0.571 · 0.522 | 0.511 · 0.533 | 0.548 · 0.141 |
| **six-head CNN, AdamW, MGDA** | 0.522 · 0.531 | 0.384 · 0.467 | 0.540 · 0.154 |
| **six-head CNN, AdamW, MGDA-GN** | 0.528 · 0.520 | 0.474 · 0.540 | 0.522 · 0.103 |
| **six-head CNN, AdamW, MGDA-LN** | 0.522 · 0.375 | 0.519 · 0.512 | 0.504 · 0.141 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.474 · 0.389 | 0.543 · 0.496 | 0.549 · 0.126 |
| **six-head CNN, AdamW, SVD-PGA** | 0.487 · 0.461 | 0.435 · 0.511 | 0.507 · 0.097 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.533 · 0.493 | 0.544 · 0.580 | 0.547 · 0.197 |
| **six-head CNN, AdamW, UPGrad** | 0.488 · 0.484 | 0.475 · 0.521 | 0.487 · 0.102 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head CNN, AdamW, LS** | 0.735 [0.722, 0.750] | 0.490 [0.468, 0.516] | 0.781 [0.770, 0.790] | 0.695 · 0.550 | 0.791 · 0.615 | 0.727 · 0.606 | 0.590 · 0.227 | 0.781 · 0.437 |
| **six-head CNN, AdamW, MGDA** | 0.658 [0.643, 0.675] | 0.427 [0.409, 0.450] | 0.732 [0.721, 0.743] | 0.656 · 0.484 | 0.780 · 0.590 | 0.542 · 0.444 | 0.619 · 0.218 | 0.751 · 0.443 |
| **six-head CNN, AdamW, MGDA-GN** | 0.729 [0.711, 0.746] | 0.491 [0.472, 0.520] | 0.764 [0.752, 0.778] | 0.774 · 0.539 | 0.776 · 0.592 | 0.681 · 0.533 | 0.609 · 0.198 | 0.767 · 0.432 |
| **six-head CNN, AdamW, MGDA-LN** | 0.682 [0.665, 0.697] | 0.431 [0.412, 0.455] | 0.724 [0.711, 0.738] | 0.750 · 0.559 | 0.753 · 0.619 | 0.500 · 0.316 | 0.601 · 0.209 | 0.765 · 0.413 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.660 [0.640, 0.680] | 0.359 [0.342, 0.383] | 0.658 [0.640, 0.675] | 0.507 · 0.365 | 0.788 · 0.543 | 0.595 · 0.368 | 0.632 · 0.300 | 0.672 · 0.420 |
| **six-head CNN, AdamW, SVD-PGA** | 0.677 [0.660, 0.693] | 0.442 [0.417, 0.477] | 0.707 [0.693, 0.722] | 0.657 · 0.514 | 0.795 · 0.622 | 0.545 · 0.379 | 0.630 · 0.207 | 0.765 · 0.513 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.718 [0.698, 0.739] | 0.507 [0.481, 0.537] | 0.760 [0.744, 0.777] | 0.781 · 0.591 | 0.773 · 0.589 | 0.603 · 0.517 | 0.568 · 0.250 | 0.762 · 0.461 |
| **six-head CNN, AdamW, UPGrad** | 0.686 [0.671, 0.701] | 0.464 [0.443, 0.489] | 0.742 [0.731, 0.752] | 0.762 · 0.573 | 0.799 · 0.576 | 0.529 · 0.479 | 0.654 · 0.236 | 0.685 · 0.387 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head CNN, AdamW, LS** | 0.571 · 0.522 | 0.488 · 0.004 | 0.511 · 0.533 | 0.548 · 0.141 |
| **six-head CNN, AdamW, MGDA** | 0.522 · 0.531 | 0.490 · 0.006 | 0.384 · 0.467 | 0.540 · 0.154 |
| **six-head CNN, AdamW, MGDA-GN** | 0.528 · 0.520 | 0.480 · 0.004 | 0.474 · 0.540 | 0.522 · 0.103 |
| **six-head CNN, AdamW, MGDA-LN** | 0.522 · 0.375 | 0.480 · 0.008 | 0.519 · 0.512 | 0.504 · 0.141 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.474 · 0.389 | 0.390 · 0.004 | 0.543 · 0.496 | 0.549 · 0.126 |
| **six-head CNN, AdamW, SVD-PGA** | 0.487 · 0.461 | 0.466 · 0.004 | 0.435 · 0.511 | 0.507 · 0.097 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.533 · 0.493 | 0.478 · 0.004 | 0.544 · 0.580 | 0.547 · 0.197 |
| **six-head CNN, AdamW, UPGrad** | 0.488 · 0.484 | 0.496 · 0.005 | 0.475 · 0.521 | 0.487 · 0.102 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head CNN, AdamW, LS** | 0.677 [0.666, 0.688] | 0.847 [0.840, 0.855] | 0.760 [0.749, 0.769] | 0.551 · 0.859 | 0.686 · 0.873 | 0.690 · 0.913 | 0.669 · 0.780 | 0.717 · 0.880 |
| **six-head CNN, AdamW, MGDA** | 0.675 [0.662, 0.689] | 0.829 [0.820, 0.839] | 0.735 [0.724, 0.745] | 0.664 · 0.824 | 0.689 · 0.839 | 0.682 · 0.888 | 0.675 · 0.778 | 0.698 · 0.877 |
| **six-head CNN, AdamW, MGDA-GN** | 0.675 [0.659, 0.692] | 0.824 [0.815, 0.833] | 0.735 [0.724, 0.747] | 0.632 · 0.812 | 0.684 · 0.843 | 0.744 · 0.918 | 0.656 · 0.785 | 0.653 · 0.798 |
| **six-head CNN, AdamW, MGDA-LN** | 0.679 [0.663, 0.695] | 0.838 [0.827, 0.850] | 0.750 [0.736, 0.764] | 0.619 · 0.834 | 0.667 · 0.853 | 0.748 · 0.907 | 0.667 · 0.803 | 0.698 · 0.850 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.671 [0.655, 0.685] | 0.841 [0.833, 0.849] | 0.750 [0.738, 0.763] | 0.630 · 0.845 | 0.672 · 0.835 | 0.690 · 0.915 | 0.654 · 0.769 | 0.698 · 0.874 |
| **six-head CNN, AdamW, SVD-PGA** | 0.706 [0.690, 0.721] | 0.849 [0.839, 0.858] | 0.752 [0.741, 0.763] | 0.676 · 0.839 | 0.691 · 0.857 | 0.763 · 0.907 | 0.690 · 0.804 | 0.707 · 0.850 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.688 [0.674, 0.701] | 0.831 [0.819, 0.844] | 0.738 [0.727, 0.749] | 0.630 · 0.839 | 0.670 · 0.831 | 0.719 · 0.895 | 0.660 · 0.805 | 0.733 · 0.851 |
| **six-head CNN, AdamW, UPGrad** | 0.690 [0.675, 0.705] | 0.842 [0.835, 0.850] | 0.753 [0.743, 0.762] | 0.680 · 0.848 | 0.672 · 0.861 | 0.752 · 0.912 | 0.688 · 0.783 | 0.693 · 0.877 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.517 · 0.572 | 0.549 · 0.945 | 0.548 · 0.440 | 0.461 · 0.719 |
| **six-head CNN, AdamW, MGDA** | 0.477 · 0.514 | 0.494 · 0.945 | 0.506 · 0.360 | 0.482 · 0.667 |
| **six-head CNN, AdamW, MGDA-GN** | 0.514 · 0.607 | 0.500 · 0.952 | 0.516 · 0.379 | 0.497 · 0.631 |
| **six-head CNN, AdamW, MGDA-LN** | 0.496 · 0.567 | 0.535 · 0.955 | 0.529 · 0.395 | 0.495 · 0.718 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.480 · 0.542 | 0.533 · 0.945 | 0.527 · 0.445 | 0.454 · 0.714 |
| **six-head CNN, AdamW, SVD-PGA** | 0.523 · 0.591 | 0.551 · 0.966 | 0.495 · 0.326 | 0.546 · 0.688 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.529 · 0.574 | 0.529 · 0.957 | 0.508 · 0.366 | 0.480 · 0.686 |
| **six-head CNN, AdamW, UPGrad** | 0.497 · 0.545 | 0.553 · 0.944 | 0.496 · 0.364 | 0.516 · 0.685 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head CNN, AdamW, LS** | 0.586 [0.572, 0.599] | 0.651 [0.634, 0.672] | 0.645 [0.630, 0.660] | 0.535 · 0.721 | 0.585 · 0.657 | 0.530 · 0.789 | 0.562 · 0.557 | 0.614 · 0.638 |
| **six-head CNN, AdamW, MGDA** | 0.558 [0.541, 0.575] | 0.614 [0.596, 0.637] | 0.613 [0.597, 0.627] | 0.561 · 0.714 | 0.589 · 0.618 | 0.518 · 0.699 | 0.537 · 0.564 | 0.641 · 0.602 |
| **six-head CNN, AdamW, MGDA-GN** | 0.599 [0.581, 0.618] | 0.611 [0.595, 0.632] | 0.629 [0.614, 0.645] | 0.575 · 0.726 | 0.578 · 0.571 | 0.711 · 0.827 | 0.549 · 0.535 | 0.568 · 0.542 |
| **six-head CNN, AdamW, MGDA-LN** | 0.598 [0.580, 0.618] | 0.643 [0.623, 0.668] | 0.646 [0.627, 0.665] | 0.554 · 0.698 | 0.585 · 0.666 | 0.650 · 0.772 | 0.562 · 0.577 | 0.649 · 0.551 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.562 [0.543, 0.580] | 0.650 [0.628, 0.673] | 0.640 [0.622, 0.657] | 0.552 · 0.687 | 0.578 · 0.578 | 0.549 · 0.807 | 0.540 · 0.569 | 0.574 · 0.630 |
| **six-head CNN, AdamW, SVD-PGA** | 0.621 [0.603, 0.638] | 0.630 [0.608, 0.657] | 0.638 [0.622, 0.655] | 0.620 · 0.715 | 0.584 · 0.645 | 0.688 · 0.784 | 0.581 · 0.592 | 0.622 · 0.533 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.600 [0.585, 0.616] | 0.636 [0.616, 0.663] | 0.635 [0.620, 0.648] | 0.597 · 0.740 | 0.573 · 0.632 | 0.602 · 0.772 | 0.555 · 0.570 | 0.633 · 0.549 |
| **six-head CNN, AdamW, UPGrad** | 0.600 [0.583, 0.618] | 0.633 [0.612, 0.657] | 0.636 [0.621, 0.650] | 0.579 · 0.707 | 0.605 · 0.671 | 0.655 · 0.784 | 0.574 · 0.575 | 0.646 · 0.589 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head CNN, AdamW, LS** | 0.517 · 0.572 | 0.548 · 0.440 | 0.461 · 0.719 |
| **six-head CNN, AdamW, MGDA** | 0.477 · 0.514 | 0.506 · 0.360 | 0.482 · 0.667 |
| **six-head CNN, AdamW, MGDA-GN** | 0.514 · 0.607 | 0.516 · 0.379 | 0.497 · 0.631 |
| **six-head CNN, AdamW, MGDA-LN** | 0.496 · 0.567 | 0.529 · 0.395 | 0.495 · 0.718 |
| **six-head CNN, AdamW, MGDA-LGN** | 0.480 · 0.542 | 0.527 · 0.445 | 0.454 · 0.714 |
| **six-head CNN, AdamW, SVD-PGA** | 0.523 · 0.591 | 0.495 · 0.326 | 0.546 · 0.688 |
| **six-head CNN, AdamW, OSNMF-PGA** | 0.529 · 0.574 | 0.508 · 0.366 | 0.480 · 0.686 |
| **six-head CNN, AdamW, UPGrad** | 0.497 · 0.545 | 0.496 · 0.364 | 0.516 · 0.685 |
