# Six-head CNN (MOO): small ResNet, AdamW, 204 bands

**Training.** AdamW lr 0.001, weight decay 0.1, dropout 0.25 (a tuning-grid setting ([tuning_grid/README.md](../../../tuning_grid/README.md)); the plan's AdamW setting is lr 0.001, weight decay 0.01, dropout 0.5). Folder `moo_single_task_learning/results/small_resnet_adamw_dropout0.25_wd0.1`.

**What finished.**

- six-head small ResNet, AdamW, LS: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA: seed 0 on folds 1, 2, 3, 4; seeds 0–4 on fold 5
- six-head small ResNet, AdamW, MGDA-GN: seed 0 on folds 1, 3, 4, 5; seeds 0–4 on fold 2
- six-head small ResNet, AdamW, MGDA-LN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, MGDA-LGN: seed 0 on all 5 folds
- six-head small ResNet, AdamW, SVD-PGA: seed 0 on all 5 folds
- six-head small ResNet, AdamW, OSNMF-PGA: seed 0 on folds 1, 2, 3, 5; seeds 0–4 on fold 4
- six-head small ResNet, AdamW, UPGrad: seed 0 on all 5 folds

**How to read it.** Each fold tests one held-out field row, never seen in training; the row after it picks the training epoch (validation). A model's score uses the mean probability of the seeds that finished each fold. Balanced accuracy (BA) calls a leaf diseased at P ≥ 0.5 (for variety, its most likely variety); chance is 0.5 (0.25 for variety). AUPRC is the area under the precision-recall curve (average precision); its chance level is the share of diseased leaves, given in the *chance* line. 95% intervals come from 2000 resamples of leaves within each field row × class. *Italic* lines are references on the same leaves; **bold** lines are this folder's models. Every model ranked: [ALL_RUNS.md](../../../ALL_RUNS.md); every fixed method per task: [RESULTS.md](../../../RESULTS.md); each method tuned per fold: [RESULTS_TUNED.md](../../../RESULTS_TUNED.md); every other metric: `metrics.md` here.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |  |  |  |  |  |
| *logistic regression (204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] | 0.635 · 0.743 | 0.975 · 0.997 | 0.980 · 0.997 | 0.940 · 0.979 | 0.895 · 0.990 |
| **six-head small ResNet, AdamW, LS** | 0.896 [0.882, 0.909] | 0.979 [0.973, 0.984] | 0.991 [0.989, 0.994] | 0.610 · 0.787 | 0.980 · 0.999 | 0.985 · 1.000 | 0.970 · 0.981 | 0.935 · 1.000 |
| **six-head small ResNet, AdamW, MGDA** | 0.786 [0.769, 0.803] | 0.883 [0.870, 0.895] | 0.942 [0.936, 0.948] | 0.245 · 0.418 | 0.930 · 0.981 | 0.980 · 0.999 | 0.880 · 0.913 | 0.895 · 0.995 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.793 [0.780, 0.805] | 0.901 [0.888, 0.913] | 0.954 [0.948, 0.960] | 0.245 · 0.481 | 0.990 · 0.999 | 0.980 · 0.994 | 0.795 · 0.932 | 0.955 · 0.975 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.802 [0.785, 0.820] | 0.880 [0.866, 0.894] | 0.941 [0.933, 0.948] | 0.515 · 0.562 | 0.895 · 0.933 | 0.985 · 0.999 | 0.730 · 0.826 | 0.885 · 0.956 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.834 [0.817, 0.850] | 0.876 [0.857, 0.896] | 0.951 [0.944, 0.958] | 0.715 · 0.742 | 0.900 · 0.912 | 0.990 · 0.999 | 0.690 · 0.855 | 0.875 · 0.950 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.793 [0.778, 0.808] | 0.918 [0.909, 0.927] | 0.954 [0.948, 0.960] | 0.460 · 0.601 | 0.985 · 0.997 | 0.985 · 0.990 | 0.790 · 0.968 | 0.745 · 0.960 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.831 [0.820, 0.842] | 0.886 [0.877, 0.895] | 0.938 [0.933, 0.943] | 0.290 · 0.368 | 0.950 · 0.993 | 0.985 · 0.999 | 0.975 · 0.997 | 0.955 · 0.993 |
| **six-head small ResNet, AdamW, UPGrad** | 0.870 [0.855, 0.885] | 0.950 [0.943, 0.957] | 0.973 [0.969, 0.977] | 0.525 · 0.652 | 0.985 · 1.000 | 0.995 · 1.000 | 0.980 · 0.984 | 0.865 · 0.996 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] | 0.692 · 0.536 | 0.709 · 0.549 | 0.729 · 0.602 | 0.529 · 0.196 | 0.704 · 0.414 |
| *logistic regression (204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] | 0.574 · 0.507 | 0.636 · 0.618 | 0.627 · 0.465 | 0.495 · 0.172 | 0.634 · 0.437 |
| **six-head small ResNet, AdamW, LS** | 0.635 [0.616, 0.653] | 0.476 [0.457, 0.501] | 0.672 [0.655, 0.689] | 0.607 · 0.510 | 0.703 · 0.627 | 0.638 · 0.565 | 0.533 · 0.254 | 0.701 · 0.427 |
| **six-head small ResNet, AdamW, MGDA** | 0.577 [0.554, 0.598] | 0.397 [0.377, 0.426] | 0.603 [0.582, 0.624] | 0.401 · 0.324 | 0.678 · 0.579 | 0.578 · 0.521 | 0.552 · 0.251 | 0.649 · 0.434 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.601 [0.587, 0.616] | 0.482 [0.464, 0.505] | 0.666 [0.653, 0.680] | 0.572 · 0.572 | 0.709 · 0.624 | 0.524 · 0.508 | 0.529 · 0.209 | 0.644 · 0.394 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.628 [0.610, 0.646] | 0.498 [0.476, 0.522] | 0.688 [0.673, 0.703] | 0.587 · 0.585 | 0.651 · 0.586 | 0.675 · 0.639 | 0.529 · 0.227 | 0.687 · 0.443 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.641 [0.625, 0.657] | 0.483 [0.459, 0.514] | 0.640 [0.620, 0.659] | 0.679 · 0.497 | 0.637 · 0.628 | 0.495 · 0.339 | 0.500 · 0.218 | 0.662 · 0.422 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.616 [0.599, 0.631] | 0.392 [0.373, 0.417] | 0.586 [0.572, 0.599] | 0.631 · 0.539 | 0.701 · 0.634 | 0.646 · 0.592 | 0.534 · 0.242 | 0.500 · 0.233 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.578 [0.560, 0.595] | 0.450 [0.433, 0.471] | 0.625 [0.611, 0.640] | 0.601 · 0.560 | 0.699 · 0.606 | 0.485 · 0.478 | 0.516 · 0.252 | 0.622 · 0.382 |
| **six-head small ResNet, AdamW, UPGrad** | 0.646 [0.633, 0.660] | 0.527 [0.507, 0.552] | 0.706 [0.692, 0.721] | 0.539 · 0.563 | 0.699 · 0.652 | 0.691 · 0.576 | 0.558 · 0.260 | 0.708 · 0.392 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.437 | 0.500 · 0.402 | 0.500 · 0.103 |
| *logistic regression* | 0.437 · 0.379 | 0.474 · 0.441 | 0.499 · 0.126 |
| **six-head small ResNet, AdamW, LS** | 0.496 · 0.412 | 0.475 · 0.536 | 0.512 · 0.106 |
| **six-head small ResNet, AdamW, MGDA** | 0.450 · 0.394 | 0.514 · 0.535 | 0.532 · 0.104 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.490 · 0.469 | 0.420 · 0.530 | 0.502 · 0.126 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.516 · 0.528 | 0.479 · 0.530 | 0.509 · 0.113 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.607 · 0.529 | 0.542 · 0.527 | 0.560 · 0.184 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.596 · 0.461 | 0.486 · 0.478 | 0.436 · 0.099 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.481 · 0.460 | 0.427 · 0.517 | 0.484 · 0.102 |
| **six-head small ResNet, AdamW, UPGrad** | 0.533 · 0.451 | 0.500 · 0.601 | 0.516 · 0.131 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] | 0.784 · 0.536 | 0.799 · 0.549 | 0.805 · 0.597 | 0.625 · 0.196 | 0.791 · 0.414 |
| *logistic regression (204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] | 0.739 · 0.502 | 0.756 · 0.592 | 0.730 · 0.423 | 0.595 · 0.165 | 0.707 · 0.428 |
| **six-head small ResNet, AdamW, LS** | 0.695 [0.677, 0.711] | 0.451 [0.430, 0.477] | 0.734 [0.719, 0.747] | 0.710 · 0.492 | 0.764 · 0.608 | 0.669 · 0.548 | 0.627 · 0.238 | 0.707 · 0.395 |
| **six-head small ResNet, AdamW, MGDA** | 0.604 [0.582, 0.627] | 0.301 [0.288, 0.318] | 0.628 [0.608, 0.647] | 0.457 · 0.268 | 0.622 · 0.308 | 0.598 · 0.517 | 0.597 · 0.188 | 0.721 · 0.427 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.685 [0.671, 0.699] | 0.467 [0.449, 0.490] | 0.751 [0.740, 0.761] | 0.673 · 0.550 | 0.799 · 0.614 | 0.586 · 0.504 | 0.625 · 0.204 | 0.715 · 0.388 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.693 [0.677, 0.709] | 0.481 [0.459, 0.506] | 0.758 [0.744, 0.770] | 0.694 · 0.571 | 0.762 · 0.585 | 0.591 · 0.439 | 0.625 · 0.211 | 0.777 · 0.441 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.691 [0.677, 0.705] | 0.465 [0.440, 0.499] | 0.723 [0.705, 0.739] | 0.771 · 0.480 | 0.759 · 0.621 | 0.496 · 0.284 | 0.500 · 0.209 | 0.737 · 0.421 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.639 [0.623, 0.654] | 0.347 [0.328, 0.370] | 0.645 [0.632, 0.657] | 0.726 · 0.526 | 0.633 · 0.567 | 0.663 · 0.587 | 0.586 · 0.239 | 0.516 · 0.203 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.618 [0.602, 0.634] | 0.403 [0.384, 0.426] | 0.673 [0.660, 0.687] | 0.717 · 0.554 | 0.684 · 0.573 | 0.496 · 0.436 | 0.610 · 0.243 | 0.610 · 0.304 |
| **six-head small ResNet, AdamW, UPGrad** | 0.723 [0.710, 0.735] | 0.516 [0.495, 0.540] | 0.779 [0.769, 0.790] | 0.673 · 0.553 | 0.795 · 0.649 | 0.722 · 0.570 | 0.645 · 0.245 | 0.753 · 0.388 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.406 | 0.500 · 0.004 | 0.500 · 0.410 | 0.500 · 0.103 |
| *logistic regression* | 0.489 · 0.372 | 0.490 · 0.006 | 0.453 · 0.416 | 0.555 · 0.163 |
| **six-head small ResNet, AdamW, LS** | 0.496 · 0.412 | 0.438 · 0.004 | 0.475 · 0.536 | 0.512 · 0.106 |
| **six-head small ResNet, AdamW, MGDA** | 0.450 · 0.394 | 0.353 · 0.005 | 0.514 · 0.535 | 0.532 · 0.104 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.490 · 0.469 | 0.474 · 0.006 | 0.420 · 0.530 | 0.502 · 0.126 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.516 · 0.528 | 0.912 · 0.027 | 0.479 · 0.530 | 0.509 · 0.113 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.607 · 0.529 | 0.494 · 0.024 | 0.542 · 0.527 | 0.560 · 0.184 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.596 · 0.461 | 0.311 · 0.004 | 0.486 · 0.478 | 0.436 · 0.099 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.481 · 0.460 | 0.365 · 0.005 | 0.427 · 0.517 | 0.484 · 0.102 |
| **six-head small ResNet, AdamW, UPGrad** | 0.533 · 0.451 | 0.460 · 0.004 | 0.500 · 0.601 | 0.516 · 0.131 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] | 0.674 · 0.852 | 0.680 · 0.831 | 0.769 · 0.869 | 0.667 · 0.787 | 0.746 · 0.843 |
| *logistic regression (204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] | 0.681 · 0.878 | 0.657 · 0.827 | 0.672 · 0.856 | 0.635 · 0.744 | 0.679 · 0.815 |
| **six-head small ResNet, AdamW, LS** | 0.657 [0.638, 0.675] | 0.831 [0.821, 0.840] | 0.730 [0.715, 0.742] | 0.653 · 0.879 | 0.697 · 0.870 | 0.701 · 0.893 | 0.658 · 0.776 | 0.604 · 0.853 |
| **six-head small ResNet, AdamW, MGDA** | 0.668 [0.652, 0.684] | 0.838 [0.831, 0.847] | 0.739 [0.728, 0.751] | 0.628 · 0.861 | 0.672 · 0.848 | 0.767 · 0.914 | 0.650 · 0.776 | 0.664 · 0.874 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.659 [0.645, 0.673] | 0.831 [0.823, 0.839] | 0.716 [0.705, 0.726] | 0.651 · 0.849 | 0.677 · 0.863 | 0.686 · 0.906 | 0.673 · 0.815 | 0.652 · 0.857 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.680 [0.662, 0.698] | 0.833 [0.824, 0.843] | 0.733 [0.721, 0.745] | 0.672 · 0.870 | 0.680 · 0.860 | 0.747 · 0.871 | 0.656 · 0.796 | 0.671 · 0.835 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.670 [0.654, 0.685] | 0.839 [0.828, 0.850] | 0.745 [0.731, 0.758] | 0.669 · 0.847 | 0.692 · 0.867 | 0.718 · 0.910 | 0.615 · 0.765 | 0.710 · 0.884 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.673 [0.654, 0.692] | 0.808 [0.798, 0.818] | 0.718 [0.703, 0.732] | 0.662 · 0.863 | 0.680 · 0.844 | 0.772 · 0.917 | 0.652 · 0.768 | 0.646 · 0.749 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.697 [0.679, 0.715] | 0.842 [0.833, 0.851] | 0.746 [0.733, 0.760] | 0.634 · 0.845 | 0.692 · 0.870 | 0.761 · 0.918 | 0.692 · 0.795 | 0.693 · 0.798 |
| **six-head small ResNet, AdamW, UPGrad** | 0.675 [0.662, 0.689] | 0.835 [0.826, 0.843] | 0.727 [0.717, 0.738] | 0.656 · 0.879 | 0.692 · 0.865 | 0.747 · 0.893 | 0.679 · 0.790 | 0.663 · 0.852 |

Fold k tests on row Rk of every variety (4 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.960 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.668 · 0.952 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.506 · 0.549 | 0.605 · 0.947 | 0.462 · 0.314 | 0.494 · 0.718 |
| **six-head small ResNet, AdamW, MGDA** | 0.477 · 0.515 | 0.496 · 0.941 | 0.492 · 0.354 | 0.506 · 0.676 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.478 · 0.516 | 0.490 · 0.978 | 0.487 · 0.326 | 0.456 · 0.644 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.480 · 0.543 | 0.527 · 0.949 | 0.498 · 0.367 | 0.539 · 0.706 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.458 · 0.530 | 0.488 · 0.967 | 0.522 · 0.414 | 0.523 · 0.711 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.525 · 0.576 | 0.565 · 0.941 | 0.480 · 0.328 | 0.514 · 0.697 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.508 · 0.567 | 0.595 · 0.968 | 0.498 · 0.355 | 0.573 · 0.704 |
| **six-head small ResNet, AdamW, UPGrad** | 0.488 · 0.521 | 0.543 · 0.963 | 0.492 · 0.320 | 0.494 · 0.689 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] | Fold 1 (R1): BA · AUPRC | Fold 2 (R2): BA · AUPRC | Fold 3 (R3): BA · AUPRC | Fold 4 (R4): BA · AUPRC | Fold 5 (R5): BA · AUPRC |
|---|---|---|---|---|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |  |  |  |  |  |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] | 0.587 · 0.707 | 0.571 · 0.599 | 0.690 · 0.730 | 0.562 · 0.542 | 0.644 · 0.596 |
| *logistic regression (204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] | 0.604 · 0.751 | 0.572 · 0.659 | 0.626 · 0.738 | 0.544 · 0.560 | 0.614 · 0.599 |
| **six-head small ResNet, AdamW, LS** | 0.560 [0.538, 0.583] | 0.605 [0.583, 0.633] | 0.603 [0.583, 0.621] | 0.575 · 0.731 | 0.592 · 0.665 | 0.574 · 0.763 | 0.525 · 0.530 | 0.577 · 0.557 |
| **six-head small ResNet, AdamW, MGDA** | 0.588 [0.569, 0.606] | 0.624 [0.602, 0.648] | 0.613 [0.594, 0.631] | 0.558 · 0.710 | 0.559 · 0.592 | 0.675 · 0.782 | 0.573 · 0.549 | 0.638 · 0.610 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.553 [0.537, 0.571] | 0.590 [0.572, 0.613] | 0.591 [0.576, 0.605] | 0.570 · 0.747 | 0.571 · 0.606 | 0.529 · 0.748 | 0.553 · 0.527 | 0.614 · 0.579 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.571 [0.549, 0.592] | 0.627 [0.603, 0.656] | 0.614 [0.597, 0.631] | 0.571 · 0.745 | 0.595 · 0.651 | 0.638 · 0.809 | 0.517 · 0.526 | 0.564 · 0.541 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.588 [0.569, 0.607] | 0.631 [0.609, 0.662] | 0.638 [0.621, 0.656] | 0.580 · 0.701 | 0.590 · 0.612 | 0.634 · 0.794 | 0.540 · 0.530 | 0.676 · 0.676 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.585 [0.565, 0.605] | 0.630 [0.610, 0.652] | 0.621 [0.603, 0.639] | 0.541 · 0.742 | 0.647 · 0.700 | 0.667 · 0.806 | 0.542 · 0.539 | 0.606 · 0.600 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.604 [0.583, 0.624] | 0.644 [0.625, 0.665] | 0.641 [0.623, 0.658] | 0.579 · 0.719 | 0.600 · 0.668 | 0.652 · 0.806 | 0.543 · 0.562 | 0.624 · 0.600 |
| **six-head small ResNet, AdamW, UPGrad** | 0.580 [0.563, 0.597] | 0.615 [0.595, 0.641] | 0.606 [0.591, 0.620] | 0.561 · 0.731 | 0.590 · 0.694 | 0.638 · 0.767 | 0.568 · 0.537 | 0.627 · 0.612 |

Fold k tests on row Rk of every variety (3 field rows, since each variety has its own rows R1–R5); the next row (R1 after R5) is validation and the other 3 train.

Per variety, balanced accuracy · AUPRC (pooled scores can come from telling the varieties apart; within one variety the variety-only rule scores exactly chance):

| model | Baco | Chardonnay | Vidal |
|---|---|---|---|
| *variety-only rule* | 0.500 · 0.533 | 0.500 · 0.354 | 0.500 · 0.701 |
| *logistic regression* | 0.467 · 0.516 | 0.536 · 0.484 | 0.495 · 0.704 |
| **six-head small ResNet, AdamW, LS** | 0.506 · 0.549 | 0.462 · 0.314 | 0.494 · 0.718 |
| **six-head small ResNet, AdamW, MGDA** | 0.477 · 0.515 | 0.492 · 0.354 | 0.506 · 0.676 |
| **six-head small ResNet, AdamW, MGDA-GN** | 0.478 · 0.516 | 0.487 · 0.326 | 0.456 · 0.644 |
| **six-head small ResNet, AdamW, MGDA-LN** | 0.480 · 0.543 | 0.498 · 0.367 | 0.539 · 0.706 |
| **six-head small ResNet, AdamW, MGDA-LGN** | 0.458 · 0.530 | 0.522 · 0.414 | 0.523 · 0.711 |
| **six-head small ResNet, AdamW, SVD-PGA** | 0.525 · 0.576 | 0.480 · 0.328 | 0.514 · 0.697 |
| **six-head small ResNet, AdamW, OSNMF-PGA** | 0.508 · 0.567 | 0.498 · 0.355 | 0.573 · 0.704 |
| **six-head small ResNet, AdamW, UPGrad** | 0.488 · 0.521 | 0.492 · 0.320 | 0.494 · 0.689 |
