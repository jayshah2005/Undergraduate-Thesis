# Six-head CNN (MOO): small ResNet, SGD, 204 bands

**Training.** SGD lr 0.1, weight decay 0.005, dropout 0.5, momentum 0.9 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_sgd_lr0.1_wd0.005`.

**What finished.**

- six-head small ResNet, SGD, LS: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-GN: seed 0 on folds 1, 2, 4, 5; seeds 0–4 on fold 3
- six-head small ResNet, SGD, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, SGD, MGDA-LGN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, SGD, OSNMF-PGA: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, SGD, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, SGD, LS** | 0.443 [0.425, 0.460] | 0.577 [0.561, 0.598] | 0.786 [0.774, 0.798] | 0.385 · 0.676 | 0.435 · 0.750 | 0.550 · 0.680 | 0.420 · 0.559 | 0.420 · 0.539 |
| **six-head small ResNet, SGD, MGDA** | 0.852 [0.835, 0.869] | 0.886 [0.871, 0.902] | 0.948 [0.942, 0.954] | 0.745 · 0.875 | 0.845 · 0.905 | 0.930 · 0.987 | 0.905 · 0.911 | 0.835 · 0.909 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.814 [0.798, 0.830] | 0.871 [0.856, 0.885] | 0.929 [0.921, 0.936] | 0.530 · 0.701 | 0.870 · 0.928 | 0.990 · 0.996 | 0.935 · 0.970 | 0.745 · 0.891 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.789 [0.768, 0.808] | 0.844 [0.828, 0.862] | 0.920 [0.910, 0.929] | 0.605 · 0.741 | 0.825 · 0.933 | 0.910 · 0.988 | 0.815 · 0.828 | 0.790 · 0.919 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.817 [0.801, 0.833] | 0.877 [0.862, 0.894] | 0.952 [0.945, 0.958] | 0.575 · 0.640 | 0.925 · 0.980 | 0.985 · 0.994 | 0.855 · 0.927 | 0.745 · 0.840 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.777 [0.759, 0.795] | 0.835 [0.821, 0.850] | 0.916 [0.908, 0.924] | 0.670 · 0.667 | 0.745 · 0.884 | 0.960 · 0.995 | 0.795 · 0.973 | 0.715 · 0.949 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.799 [0.782, 0.816] | 0.833 [0.817, 0.849] | 0.908 [0.899, 0.916] | 0.530 · 0.620 | 0.920 · 0.947 | 0.920 · 0.976 | 0.755 · 0.946 | 0.870 · 0.971 |
| **six-head small ResNet, SGD, UPGrad** | 0.780 [0.760, 0.801] | 0.849 [0.833, 0.865] | 0.934 [0.925, 0.942] | 0.630 · 0.808 | 0.790 · 0.866 | 0.870 · 0.974 | 0.865 · 0.932 | 0.745 · 0.886 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, SGD, LS** | 0.555 [0.547, 0.562] | 0.411 [0.388, 0.441] | 0.564 [0.553, 0.575] | 0.500 · 0.379 | 0.616 · 0.659 | 0.500 · 0.515 | 0.500 · 0.315 | 0.503 · 0.421 |
| **six-head small ResNet, SGD, MGDA** | 0.564 [0.546, 0.582] | 0.411 [0.398, 0.433] | 0.581 [0.568, 0.593] | 0.504 · 0.492 | 0.646 · 0.639 | 0.500 · 0.437 | 0.587 · 0.281 | 0.538 · 0.387 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.609 [0.594, 0.622] | 0.466 [0.444, 0.494] | 0.636 [0.620, 0.652] | 0.616 · 0.472 | 0.701 · 0.642 | 0.500 · 0.462 | 0.515 · 0.224 | 0.639 · 0.353 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.566 [0.552, 0.579] | 0.473 [0.448, 0.500] | 0.637 [0.621, 0.652] | 0.524 · 0.473 | 0.624 · 0.640 | 0.493 · 0.435 | 0.574 · 0.247 | 0.692 · 0.432 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.614 [0.596, 0.632] | 0.484 [0.460, 0.511] | 0.665 [0.649, 0.681] | 0.504 · 0.451 | 0.684 · 0.629 | 0.467 · 0.461 | 0.576 · 0.261 | 0.629 · 0.397 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.597 [0.584, 0.610] | 0.463 [0.445, 0.487] | 0.625 [0.611, 0.639] | 0.501 · 0.517 | 0.672 · 0.582 | 0.500 · 0.529 | 0.524 · 0.191 | 0.675 · 0.409 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.596 [0.579, 0.614] | 0.418 [0.400, 0.444] | 0.603 [0.587, 0.620] | 0.536 · 0.510 | 0.695 · 0.645 | 0.494 · 0.463 | 0.533 · 0.290 | 0.673 · 0.394 |
| **six-head small ResNet, SGD, UPGrad** | 0.578 [0.562, 0.593] | 0.471 [0.450, 0.503] | 0.615 [0.600, 0.630] | 0.516 · 0.560 | 0.484 · 0.635 | 0.495 · 0.410 | 0.578 · 0.251 | 0.679 · 0.445 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, SGD, LS** | 0.552 · 0.455 | 0.554 · 0.537 | 0.482 · 0.099 |
| **six-head small ResNet, SGD, MGDA** | 0.486 · 0.441 | 0.459 · 0.487 | 0.543 · 0.127 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.499 · 0.407 | 0.530 · 0.540 | 0.492 · 0.104 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.455 · 0.431 | 0.458 · 0.546 | 0.522 · 0.126 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.580 · 0.467 | 0.546 · 0.560 | 0.536 · 0.136 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.516 · 0.481 | 0.535 · 0.528 | 0.491 · 0.122 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.502 · 0.367 | 0.469 · 0.500 | 0.514 · 0.111 |
| **six-head small ResNet, SGD, UPGrad** | 0.580 · 0.551 | 0.466 · 0.533 | 0.491 · 0.104 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, SGD, LS** | 0.530 [0.520, 0.540] | 0.313 [0.295, 0.342] | 0.561 [0.548, 0.573] | 0.507 · 0.305 | 0.551 · 0.568 | 0.500 · 0.501 | 0.427 · 0.138 | 0.534 · 0.316 |
| **six-head small ResNet, SGD, MGDA** | 0.566 [0.548, 0.584] | 0.298 [0.287, 0.313] | 0.589 [0.576, 0.602] | 0.503 · 0.349 | 0.626 · 0.369 | 0.500 · 0.435 | 0.665 · 0.279 | 0.491 · 0.230 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.664 [0.650, 0.678] | 0.439 [0.416, 0.469] | 0.716 [0.701, 0.730] | 0.683 · 0.435 | 0.769 · 0.625 | 0.500 · 0.455 | 0.562 · 0.219 | 0.740 · 0.353 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.603 [0.588, 0.617] | 0.376 [0.356, 0.405] | 0.684 [0.667, 0.701] | 0.643 · 0.460 | 0.642 · 0.597 | 0.445 · 0.320 | 0.657 · 0.243 | 0.700 · 0.334 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.619 [0.601, 0.636] | 0.402 [0.378, 0.434] | 0.675 [0.659, 0.690] | 0.547 · 0.397 | 0.648 · 0.588 | 0.479 · 0.443 | 0.590 · 0.227 | 0.652 · 0.343 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.627 [0.614, 0.640] | 0.411 [0.390, 0.433] | 0.653 [0.639, 0.666] | 0.532 · 0.457 | 0.688 · 0.528 | 0.500 · 0.484 | 0.574 · 0.183 | 0.738 · 0.394 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.652 [0.634, 0.669] | 0.389 [0.370, 0.414] | 0.666 [0.650, 0.680] | 0.626 · 0.494 | 0.721 · 0.629 | 0.514 · 0.367 | 0.609 · 0.280 | 0.746 · 0.385 |
| **six-head small ResNet, SGD, UPGrad** | 0.629 [0.614, 0.643] | 0.434 [0.412, 0.465] | 0.674 [0.661, 0.687] | 0.527 · 0.534 | 0.640 · 0.633 | 0.496 · 0.389 | 0.612 · 0.247 | 0.764 · 0.444 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, SGD, LS** | 0.552 · 0.455 | 0.213 · 0.004 | 0.554 · 0.537 | 0.482 · 0.099 |
| **six-head small ResNet, SGD, MGDA** | 0.486 · 0.441 | 0.285 · 0.004 | 0.459 · 0.487 | 0.543 · 0.127 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.499 · 0.407 | 0.464 · 0.007 | 0.530 · 0.540 | 0.492 · 0.104 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.455 · 0.431 | 0.386 · 0.010 | 0.458 · 0.546 | 0.522 · 0.126 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.580 · 0.467 | 0.341 · 0.005 | 0.546 · 0.560 | 0.536 · 0.136 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.516 · 0.481 | 0.363 · 0.005 | 0.535 · 0.528 | 0.491 · 0.122 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.502 · 0.367 | 0.420 · 0.006 | 0.469 · 0.500 | 0.514 · 0.111 |
| **six-head small ResNet, SGD, UPGrad** | 0.580 · 0.551 | 0.408 · 0.006 | 0.466 · 0.533 | 0.491 · 0.104 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, SGD, LS** | 0.576 [0.565, 0.588] | 0.750 [0.736, 0.763] | 0.621 [0.606, 0.635] | 0.523 · 0.815 | 0.644 · 0.818 | 0.549 · 0.835 | 0.621 · 0.728 | 0.496 · 0.578 |
| **six-head small ResNet, SGD, MGDA** | 0.686 [0.670, 0.702] | 0.811 [0.800, 0.823] | 0.711 [0.697, 0.724] | 0.607 · 0.871 | 0.689 · 0.846 | 0.754 · 0.839 | 0.658 · 0.746 | 0.650 · 0.800 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.673 [0.656, 0.689] | 0.833 [0.821, 0.843] | 0.728 [0.715, 0.740] | 0.608 · 0.848 | 0.658 · 0.858 | 0.765 · 0.909 | 0.652 · 0.771 | 0.681 · 0.816 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.616 [0.599, 0.632] | 0.818 [0.807, 0.829] | 0.706 [0.691, 0.721] | 0.580 · 0.863 | 0.662 · 0.840 | 0.503 · 0.875 | 0.637 · 0.768 | 0.629 · 0.796 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.658 [0.645, 0.672] | 0.820 [0.809, 0.830] | 0.722 [0.707, 0.736] | 0.589 · 0.776 | 0.689 · 0.854 | 0.647 · 0.856 | 0.667 · 0.776 | 0.674 · 0.843 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.660 [0.643, 0.677] | 0.813 [0.802, 0.824] | 0.700 [0.685, 0.715] | 0.673 · 0.900 | 0.690 · 0.854 | 0.682 · 0.906 | 0.685 · 0.776 | 0.638 · 0.855 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.689 [0.674, 0.705] | 0.849 [0.840, 0.859] | 0.757 [0.743, 0.771] | 0.599 · 0.832 | 0.689 · 0.866 | 0.750 · 0.900 | 0.644 · 0.772 | 0.729 · 0.883 |
| **six-head small ResNet, SGD, UPGrad** | 0.669 [0.652, 0.684] | 0.818 [0.805, 0.830] | 0.731 [0.716, 0.745] | 0.696 · 0.851 | 0.663 · 0.849 | 0.723 · 0.905 | 0.642 · 0.763 | 0.661 · 0.795 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.504 · 0.541 | 0.516 · 0.961 | 0.491 · 0.309 | 0.565 · 0.694 |
| **six-head small ResNet, SGD, MGDA** | 0.527 · 0.546 | 0.563 · 0.949 | 0.555 · 0.436 | 0.515 · 0.672 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.495 · 0.542 | 0.541 · 0.962 | 0.535 · 0.378 | 0.506 · 0.700 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.480 · 0.526 | 0.555 · 0.967 | 0.519 · 0.410 | 0.543 · 0.741 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.520 · 0.531 | 0.537 · 0.955 | 0.561 · 0.405 | 0.457 · 0.686 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.506 · 0.549 | 0.490 · 0.948 | 0.472 · 0.310 | 0.499 · 0.673 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.486 · 0.570 | 0.500 · 0.960 | 0.574 · 0.456 | 0.520 · 0.724 |
| **six-head small ResNet, SGD, UPGrad** | 0.483 · 0.504 | 0.565 · 0.953 | 0.518 · 0.443 | 0.504 · 0.709 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, SGD, LS** | 0.519 [0.508, 0.530] | 0.520 [0.507, 0.538] | 0.495 [0.480, 0.508] | 0.523 · 0.667 | 0.493 · 0.511 | 0.541 · 0.578 | 0.481 · 0.461 | 0.493 · 0.443 |
| **six-head small ResNet, SGD, MGDA** | 0.623 [0.606, 0.640] | 0.622 [0.601, 0.647] | 0.611 [0.595, 0.627] | 0.587 · 0.720 | 0.569 · 0.580 | 0.713 · 0.761 | 0.549 · 0.517 | 0.598 · 0.584 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.584 [0.565, 0.603] | 0.608 [0.585, 0.638] | 0.605 [0.588, 0.622] | 0.538 · 0.680 | 0.555 · 0.620 | 0.679 · 0.782 | 0.542 · 0.555 | 0.600 · 0.524 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.572 [0.553, 0.591] | 0.644 [0.628, 0.664] | 0.623 [0.606, 0.639] | 0.562 · 0.724 | 0.587 · 0.647 | 0.496 · 0.730 | 0.511 · 0.520 | 0.620 · 0.629 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.582 [0.566, 0.598] | 0.617 [0.600, 0.638] | 0.608 [0.588, 0.627] | 0.576 · 0.691 | 0.601 · 0.629 | 0.493 · 0.595 | 0.555 · 0.542 | 0.651 · 0.501 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.536 [0.515, 0.557] | 0.580 [0.559, 0.606] | 0.557 [0.537, 0.579] | 0.557 · 0.791 | 0.574 · 0.584 | 0.524 · 0.765 | 0.544 · 0.539 | 0.581 · 0.562 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.595 [0.576, 0.614] | 0.652 [0.626, 0.679] | 0.644 [0.624, 0.664] | 0.536 · 0.689 | 0.589 · 0.609 | 0.664 · 0.754 | 0.521 · 0.519 | 0.614 · 0.658 |
| **six-head small ResNet, SGD, UPGrad** | 0.586 [0.568, 0.604] | 0.625 [0.606, 0.650] | 0.638 [0.621, 0.655] | 0.613 · 0.702 | 0.571 · 0.657 | 0.626 · 0.773 | 0.529 · 0.526 | 0.651 · 0.594 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, SGD, LS** | 0.504 · 0.541 | 0.491 · 0.309 | 0.565 · 0.694 |
| **six-head small ResNet, SGD, MGDA** | 0.527 · 0.546 | 0.555 · 0.436 | 0.515 · 0.672 |
| **six-head small ResNet, SGD, MGDA-GN** | 0.495 · 0.542 | 0.535 · 0.378 | 0.506 · 0.700 |
| **six-head small ResNet, SGD, MGDA-LN** | 0.480 · 0.526 | 0.519 · 0.410 | 0.543 · 0.741 |
| **six-head small ResNet, SGD, MGDA-LGN** | 0.520 · 0.531 | 0.561 · 0.405 | 0.457 · 0.686 |
| **six-head small ResNet, SGD, SVD-PGA** | 0.506 · 0.549 | 0.472 · 0.310 | 0.499 · 0.673 |
| **six-head small ResNet, SGD, OSNMF-PGA** | 0.486 · 0.570 | 0.574 · 0.456 | 0.520 · 0.724 |
| **six-head small ResNet, SGD, UPGrad** | 0.483 · 0.504 | 0.518 · 0.443 | 0.504 · 0.709 |
