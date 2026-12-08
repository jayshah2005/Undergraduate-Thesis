# Results, set 2: each method tuned per fold on its own validation row

Built by `tuning_grid/score_grid.py` from the saved predictions. Set 1, every method at one fixed setting, is [RESULTS.md](RESULTS.md).

**How to read it.** A method is a network, its pooling and its optimizer, fixed on every fold. What adapts is the training setting (AdamW: learning rate, weight decay, dropout; SGD: learning rate, weight decay, dropout): each test row uses the setting with the lowest validation loss on its own validation row, so the test rows choose nothing ([tuning_grid/README.md](tuning_grid/README.md), rule fixed before the runs). Single-task CNNs choose on the mean over 5 seeds of each seed's lowest validation loss; six-head models on seed 0's, after which the chosen setting's other 4 seeds were trained. Logistic regression picks C on each fold's validation row, as in set 1. Only methods with the full grid are here: the single-task CNN and small ResNet with mean pooling, and the 8 six-head methods on both networks with AdamW and with SGD (attention pooling), all on 204 bands. ECA, CBAM, single-task attention pooling and RGB were trained at the plan's setting only, so they are on set 1 ([RESULTS.md](RESULTS.md)) alone. CNN + CBAM on pooled red blotch was also tuned, but it was added after its test score was seen, so it is left out here (it is on [tuning_grid/RESULTS.md](tuning_grid/RESULTS.md), labelled). The setting each fold chose: [tuning_grid/RESULTS.md](tuning_grid/RESULTS.md) (single-task) and `tuning_grid/results/moo_*.json` (six-head). Scores, intervals and references as on [RESULTS.md](RESULTS.md): the 5 test rows pooled into one confusion matrix, seeds averaged first; BA at P ≥ 0.5 (chance 0.5; variety 0.25); AUPRC chance is the share of diseased leaves; brackets are 95% intervals from 2000 resamples of leaves within row × class.

## Score per task

BA · AUPRC for the references; for the tuned methods, how many are finished and their median balanced accuracy with its range (the highest of many methods is optimistic, since it is picked after seeing the test rows).

| task | chance | variety-only rule | logistic regression (204 bands) | tuned methods ready | BA: median (range) |
|---|---|---|---|---|---|
| [Variety (4 classes), all 998 leaves](#variety-4-classes-all-998-leaves) | 0.250 · 0.250 |  | 0.885 · 0.963 | 32 of 34 | 0.894 (0.862–0.939) |
| [Leafroll, Baco](#leafroll-baco) | 0.500 · 0.431 |  | 0.438 · 0.424 | 2 of 2 | 0.575 (0.563–0.587) |
| [Leafroll, Chardonnay](#leafroll-chardonnay) | 0.500 · 0.488 |  | 0.533 · 0.482 | 2 of 2 | 0.532 (0.531–0.534) |
| [Leafroll, Vidal](#leafroll-vidal) | 0.500 · 0.104 |  | 0.457 · 0.115 | 2 of 2 | 0.459 (0.422–0.496) |
| [Leafroll, pooled](#leafroll-pooled) | 0.500 · 0.341 | 0.676 · 0.418 | 0.587 · 0.397 | 32 of 34 | 0.618 (0.601–0.639) |
| [Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only)](#leafroll-pooled-all-998-leaves-cab-franc-included-extra-six-head-models-only) | 0.500 · 0.257 | 0.766 · 0.416 | 0.711 · 0.377 | 30 of 32 | 0.686 (0.656–0.707) |
| [Red blotch, Baco](#red-blotch-baco) | 0.500 · 0.544 |  | 0.548 · 0.547 | 2 of 2 | 0.508 (0.498–0.517) |
| [Red blotch, Chardonnay](#red-blotch-chardonnay) | 0.500 · 0.352 |  | 0.597 · 0.467 | 2 of 2 | 0.559 (0.554–0.563) |
| [Red blotch, Vidal](#red-blotch-vidal) | 0.500 · 0.692 |  | 0.538 · 0.745 | 2 of 2 | 0.507 (0.502–0.512) |
| [Red blotch, pooled, all 998 leaves](#red-blotch-pooled-all-998-leaves) | 0.500 · 0.638 | 0.706 · 0.853 | 0.663 · 0.808 | 32 of 34 | 0.690 (0.674–0.710) |
| [Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)](#red-blotch-pooled-trained-without-cab-franc-baco--chardonnay--vidal) | 0.500 · 0.529 | 0.619 · 0.650 | 0.580 · 0.646 | 2 of 2 | 0.601 (0.598–0.604) |
| [Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)](#red-blotch-pooled-all-998-leaves-scored-without-cab-franc-same-models-as-all-998) | 0.500 · 0.529 | 0.609 · 0.647 | 0.590 · 0.640 | 32 of 34 | 0.594 (0.556–0.616) |

## Variety (4 classes), all 998 leaves

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.250 | 0.250 | 0.500 |
| *logistic regression* *(204 bands)* | 0.885 [0.870, 0.900] | 0.963 [0.954, 0.971] | 0.985 [0.981, 0.988] |
| *logistic regression* *(RGB)* | 0.675 [0.649, 0.702] | 0.693 [0.667, 0.724] | 0.864 [0.848, 0.880] |
| CNN, mean pool | 0.908 [0.898, 0.918] | 0.969 [0.963, 0.974] | 0.987 [0.985, 0.989] |
| small ResNet, mean pool | 0.907 [0.896, 0.918] | 0.966 [0.961, 0.971] | 0.984 [0.981, 0.987] |
| six-head CNN, AdamW, LS | 0.888 [0.876, 0.900] | 0.965 [0.961, 0.969] | 0.984 [0.982, 0.986] |
| six-head CNN, AdamW, MGDA | 0.889 [0.875, 0.904] | 0.958 [0.949, 0.966] | 0.983 [0.979, 0.986] |
| six-head CNN, AdamW, MGDA-GN | 0.904 [0.893, 0.914] | 0.973 [0.969, 0.977] | 0.989 [0.988, 0.991] |
| six-head CNN, AdamW, MGDA-LN | 0.896 [0.882, 0.910] | 0.962 [0.954, 0.969] | 0.985 [0.981, 0.988] |
| six-head CNN, AdamW, MGDA-LGN | 0.875 [0.861, 0.889] | 0.951 [0.943, 0.959] | 0.978 [0.974, 0.982] |
| six-head CNN, AdamW, SVD-PGA | 0.877 [0.863, 0.890] | 0.955 [0.948, 0.961] | 0.982 [0.979, 0.985] |
| six-head CNN, AdamW, OSNMF-PGA | 0.895 [0.883, 0.906] | 0.968 [0.963, 0.973] | 0.987 [0.984, 0.989] |
| six-head CNN, AdamW, UPGrad | 0.893 [0.882, 0.904] | 0.972 [0.968, 0.976] | 0.989 [0.987, 0.990] |
| six-head small ResNet, AdamW, LS | 0.888 [0.876, 0.899] | 0.967 [0.962, 0.970] | 0.985 [0.983, 0.987] |
| six-head small ResNet, AdamW, MGDA | 0.881 [0.868, 0.894] | 0.925 [0.914, 0.935] | 0.970 [0.966, 0.974] |
| six-head small ResNet, AdamW, MGDA-GN | 0.862 [0.848, 0.875] | 0.923 [0.912, 0.933] | 0.966 [0.960, 0.971] |
| six-head small ResNet, AdamW, MGDA-LN | 0.878 [0.863, 0.892] | 0.942 [0.932, 0.950] | 0.974 [0.969, 0.977] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.890 [0.875, 0.904] | 0.950 [0.939, 0.960] | 0.979 [0.975, 0.983] |
| six-head small ResNet, AdamW, SVD-PGA | 0.889 [0.875, 0.902] | 0.952 [0.944, 0.961] | 0.980 [0.976, 0.984] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.872 [0.858, 0.885] | 0.935 [0.929, 0.942] | 0.973 [0.969, 0.976] |
| six-head small ResNet, AdamW, UPGrad | 0.900 [0.889, 0.911] | 0.972 [0.968, 0.976] | 0.988 [0.985, 0.990] |
| six-head CNN, SGD, LS | 0.934 [0.924, 0.944] | 0.980 [0.974, 0.985] | 0.992 [0.990, 0.994] |
| six-head CNN, SGD, MGDA | 0.897 [0.883, 0.910] | 0.945 [0.935, 0.953] | 0.975 [0.970, 0.979] |
| six-head CNN, SGD, MGDA-GN | 0.889 [0.876, 0.902] | 0.967 [0.962, 0.973] | 0.987 [0.985, 0.990] |
| six-head CNN, SGD, MGDA-LN | 0.901 [0.888, 0.913] | 0.963 [0.955, 0.970] | 0.985 [0.982, 0.988] |
| six-head CNN, SGD, MGDA-LGN | 0.889 [0.876, 0.901] | 0.963 [0.954, 0.969] | 0.985 [0.981, 0.987] |
| six-head CNN, SGD, SVD-PGA | 0.901 [0.888, 0.914] | 0.953 [0.943, 0.962] | 0.979 [0.974, 0.984] |
| six-head CNN, SGD, OSNMF-PGA | 0.904 [0.893, 0.914] | 0.964 [0.955, 0.970] | 0.985 [0.982, 0.989] |
| six-head CNN, SGD, UPGrad | 0.903 [0.892, 0.914] | 0.967 [0.962, 0.972] | 0.985 [0.983, 0.987] |
| six-head small ResNet, SGD, LS | 0.922 [0.910, 0.934] | 0.980 [0.976, 0.984] | 0.992 [0.990, 0.994] |
| six-head small ResNet, SGD, MGDA | 0.896 [0.881, 0.910] | 0.958 [0.948, 0.966] | 0.983 [0.978, 0.986] |
| six-head small ResNet, SGD, MGDA-GN | 0.936 [0.924, 0.947] | 0.979 [0.974, 0.985] | 0.991 [0.989, 0.994] |
| six-head small ResNet, SGD, MGDA-LN | 0.892 [0.877, 0.907] | 0.956 [0.944, 0.967] | 0.981 [0.976, 0.985] |
| six-head small ResNet, SGD, MGDA-LGN | 0.882 [0.867, 0.897] | 0.966 [0.960, 0.972] | 0.986 [0.983, 0.988] |
| six-head small ResNet, SGD, SVD-PGA | 0.939 [0.926, 0.951] | 0.968 [0.957, 0.978] | 0.986 [0.980, 0.990] |
| six-head small ResNet, SGD, OSNMF-PGA | pending (9 of 25 seed × fold files missing) |  |  |
| six-head small ResNet, SGD, UPGrad | pending (no choice recorded yet) |  |  |

## Leafroll, Baco

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.431 | 0.500 |
| *logistic regression* *(204 bands)* | 0.438 [0.385, 0.493] | 0.424 [0.383, 0.491] | 0.468 [0.402, 0.538] |
| *logistic regression* *(RGB)* | 0.427 [0.380, 0.474] | 0.406 [0.383, 0.452] | 0.410 [0.373, 0.451] |
| CNN, mean pool | 0.587 [0.558, 0.617] | 0.491 [0.462, 0.545] | 0.566 [0.542, 0.590] |
| small ResNet, mean pool | 0.563 [0.531, 0.597] | 0.506 [0.474, 0.550] | 0.566 [0.541, 0.591] |

## Leafroll, Chardonnay

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.488 | 0.500 |
| *logistic regression* *(204 bands)* | 0.533 [0.473, 0.593] | 0.482 [0.443, 0.546] | 0.528 [0.458, 0.599] |
| *logistic regression* *(RGB)* | 0.491 [0.431, 0.551] | 0.498 [0.445, 0.562] | 0.470 [0.400, 0.541] |
| CNN, mean pool | 0.531 [0.503, 0.558] | 0.573 [0.534, 0.620] | 0.555 [0.525, 0.586] |
| small ResNet, mean pool | 0.534 [0.506, 0.561] | 0.563 [0.523, 0.622] | 0.546 [0.518, 0.576] |

## Leafroll, Vidal

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.104 | 0.500 |
| *logistic regression* *(204 bands)* | 0.457 [0.370, 0.543] | 0.115 [0.079, 0.223] | 0.432 [0.335, 0.543] |
| *logistic regression* *(RGB)* | 0.422 [0.336, 0.510] | 0.100 [0.077, 0.176] | 0.411 [0.300, 0.529] |
| CNN, mean pool | 0.422 [0.356, 0.497] | 0.090 [0.082, 0.117] | 0.424 [0.353, 0.497] |
| small ResNet, mean pool | 0.496 [0.423, 0.569] | 0.102 [0.088, 0.137] | 0.469 [0.387, 0.554] |

## Leafroll, pooled

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.341 | 0.500 |
| *logistic regression* *(204 bands)* | 0.587 [0.557, 0.616] | 0.397 [0.374, 0.431] | 0.619 [0.594, 0.644] |
| *logistic regression* *(RGB)* | 0.573 [0.546, 0.599] | 0.427 [0.401, 0.464] | 0.622 [0.595, 0.647] |
| *variety-only rule* | 0.676 [0.676, 0.676] | 0.418 [0.418, 0.418] | 0.652 [0.652, 0.652] |
| CNN, mean pool | 0.610 [0.590, 0.630] | 0.479 [0.448, 0.516] | 0.644 [0.625, 0.663] |
| small ResNet, mean pool | 0.619 [0.599, 0.640] | 0.479 [0.449, 0.519] | 0.654 [0.635, 0.674] |
| six-head CNN, AdamW, LS | 0.630 [0.617, 0.644] | 0.502 [0.480, 0.528] | 0.676 [0.666, 0.686] |
| six-head CNN, AdamW, MGDA | 0.607 [0.592, 0.622] | 0.512 [0.494, 0.533] | 0.679 [0.669, 0.689] |
| six-head CNN, AdamW, MGDA-GN | 0.633 [0.621, 0.644] | 0.505 [0.484, 0.532] | 0.693 [0.681, 0.704] |
| six-head CNN, AdamW, MGDA-LN | 0.635 [0.622, 0.648] | 0.509 [0.488, 0.533] | 0.689 [0.678, 0.699] |
| six-head CNN, AdamW, MGDA-LGN | 0.619 [0.600, 0.638] | 0.494 [0.471, 0.520] | 0.673 [0.658, 0.687] |
| six-head CNN, AdamW, SVD-PGA | 0.622 [0.614, 0.630] | 0.487 [0.466, 0.512] | 0.678 [0.667, 0.689] |
| six-head CNN, AdamW, OSNMF-PGA | 0.639 [0.624, 0.653] | 0.519 [0.493, 0.547] | 0.698 [0.687, 0.708] |
| six-head CNN, AdamW, UPGrad | 0.611 [0.599, 0.622] | 0.493 [0.472, 0.520] | 0.667 [0.656, 0.679] |
| six-head small ResNet, AdamW, LS | 0.601 [0.588, 0.615] | 0.486 [0.467, 0.509] | 0.664 [0.653, 0.675] |
| six-head small ResNet, AdamW, MGDA | 0.607 [0.594, 0.619] | 0.470 [0.453, 0.492] | 0.644 [0.632, 0.655] |
| six-head small ResNet, AdamW, MGDA-GN | 0.618 [0.607, 0.629] | 0.507 [0.483, 0.535] | 0.680 [0.669, 0.691] |
| six-head small ResNet, AdamW, MGDA-LN | 0.618 [0.604, 0.632] | 0.501 [0.482, 0.525] | 0.676 [0.663, 0.688] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.607 [0.592, 0.622] | 0.462 [0.440, 0.490] | 0.650 [0.634, 0.665] |
| six-head small ResNet, AdamW, SVD-PGA | 0.611 [0.597, 0.625] | 0.508 [0.488, 0.534] | 0.678 [0.667, 0.688] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.612 [0.597, 0.627] | 0.481 [0.458, 0.509] | 0.672 [0.660, 0.685] |
| six-head small ResNet, AdamW, UPGrad | 0.615 [0.603, 0.628] | 0.512 [0.489, 0.538] | 0.678 [0.668, 0.688] |
| six-head CNN, SGD, LS | 0.636 [0.626, 0.646] | 0.498 [0.475, 0.527] | 0.673 [0.662, 0.684] |
| six-head CNN, SGD, MGDA | 0.602 [0.587, 0.617] | 0.474 [0.457, 0.501] | 0.660 [0.649, 0.673] |
| six-head CNN, SGD, MGDA-GN | 0.617 [0.608, 0.626] | 0.505 [0.484, 0.532] | 0.684 [0.673, 0.693] |
| six-head CNN, SGD, MGDA-LN | 0.624 [0.610, 0.638] | 0.503 [0.479, 0.534] | 0.686 [0.675, 0.698] |
| six-head CNN, SGD, MGDA-LGN | 0.612 [0.597, 0.626] | 0.480 [0.458, 0.511] | 0.676 [0.662, 0.688] |
| six-head CNN, SGD, SVD-PGA | 0.627 [0.616, 0.638] | 0.498 [0.476, 0.526] | 0.681 [0.671, 0.691] |
| six-head CNN, SGD, OSNMF-PGA | 0.621 [0.607, 0.634] | 0.500 [0.480, 0.529] | 0.686 [0.675, 0.697] |
| six-head CNN, SGD, UPGrad | 0.627 [0.614, 0.641] | 0.502 [0.481, 0.528] | 0.683 [0.671, 0.694] |
| six-head small ResNet, SGD, LS | 0.627 [0.613, 0.640] | 0.496 [0.474, 0.524] | 0.666 [0.656, 0.675] |
| six-head small ResNet, SGD, MGDA | 0.629 [0.613, 0.644] | 0.499 [0.479, 0.524] | 0.677 [0.664, 0.690] |
| six-head small ResNet, SGD, MGDA-GN | 0.609 [0.597, 0.621] | 0.506 [0.484, 0.535] | 0.679 [0.668, 0.690] |
| six-head small ResNet, SGD, MGDA-LN | 0.607 [0.590, 0.622] | 0.491 [0.466, 0.520] | 0.662 [0.649, 0.676] |
| six-head small ResNet, SGD, MGDA-LGN | 0.611 [0.597, 0.623] | 0.482 [0.459, 0.514] | 0.668 [0.654, 0.681] |
| six-head small ResNet, SGD, SVD-PGA | 0.629 [0.614, 0.643] | 0.494 [0.474, 0.522] | 0.685 [0.672, 0.697] |
| six-head small ResNet, SGD, OSNMF-PGA | pending (9 of 25 seed × fold files missing) |  |  |
| six-head small ResNet, SGD, UPGrad | pending (no choice recorded yet) |  |  |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only)

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.257 | 0.500 |
| *logistic regression* *(204 bands)* | 0.711 [0.691, 0.731] | 0.377 [0.361, 0.402] | 0.733 [0.717, 0.750] |
| *logistic regression* *(RGB)* | 0.637 [0.613, 0.662] | 0.365 [0.339, 0.402] | 0.670 [0.645, 0.695] |
| *variety-only rule* | 0.766 [0.766, 0.766] | 0.416 [0.416, 0.416] | 0.763 [0.763, 0.763] |
| six-head CNN, AdamW, LS | 0.703 [0.691, 0.716] | 0.484 [0.462, 0.510] | 0.739 [0.730, 0.749] |
| six-head CNN, AdamW, MGDA | 0.678 [0.664, 0.692] | 0.495 [0.476, 0.517] | 0.744 [0.736, 0.753] |
| six-head CNN, AdamW, MGDA-GN | 0.697 [0.686, 0.708] | 0.495 [0.475, 0.523] | 0.772 [0.763, 0.782] |
| six-head CNN, AdamW, MGDA-LN | 0.698 [0.686, 0.709] | 0.490 [0.469, 0.515] | 0.750 [0.741, 0.759] |
| six-head CNN, AdamW, MGDA-LGN | 0.697 [0.679, 0.714] | 0.480 [0.458, 0.507] | 0.750 [0.737, 0.762] |
| six-head CNN, AdamW, SVD-PGA | 0.693 [0.685, 0.702] | 0.464 [0.445, 0.488] | 0.736 [0.727, 0.745] |
| six-head CNN, AdamW, OSNMF-PGA | 0.707 [0.693, 0.720] | 0.500 [0.478, 0.529] | 0.755 [0.746, 0.764] |
| six-head CNN, AdamW, UPGrad | 0.656 [0.646, 0.667] | 0.471 [0.450, 0.496] | 0.730 [0.720, 0.739] |
| six-head small ResNet, AdamW, LS | 0.662 [0.648, 0.675] | 0.444 [0.424, 0.470] | 0.712 [0.702, 0.721] |
| six-head small ResNet, AdamW, MGDA | 0.659 [0.646, 0.671] | 0.443 [0.423, 0.465] | 0.711 [0.702, 0.721] |
| six-head small ResNet, AdamW, MGDA-GN | 0.689 [0.679, 0.698] | 0.492 [0.469, 0.518] | 0.754 [0.744, 0.763] |
| six-head small ResNet, AdamW, MGDA-LN | 0.685 [0.671, 0.698] | 0.484 [0.464, 0.509] | 0.745 [0.733, 0.757] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.675 [0.660, 0.688] | 0.434 [0.411, 0.463] | 0.712 [0.699, 0.724] |
| six-head small ResNet, AdamW, SVD-PGA | 0.684 [0.672, 0.697] | 0.485 [0.463, 0.511] | 0.731 [0.720, 0.741] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.686 [0.672, 0.700] | 0.466 [0.444, 0.495] | 0.749 [0.739, 0.759] |
| six-head small ResNet, AdamW, UPGrad | 0.681 [0.668, 0.693] | 0.492 [0.469, 0.517] | 0.739 [0.731, 0.748] |
| six-head CNN, SGD, LS | 0.690 [0.680, 0.700] | 0.484 [0.460, 0.514] | 0.752 [0.741, 0.762] |
| six-head CNN, SGD, MGDA | 0.662 [0.648, 0.677] | 0.445 [0.426, 0.471] | 0.721 [0.710, 0.732] |
| six-head CNN, SGD, MGDA-GN | 0.691 [0.682, 0.698] | 0.492 [0.471, 0.518] | 0.757 [0.748, 0.765] |
| six-head CNN, SGD, MGDA-LN | 0.687 [0.674, 0.699] | 0.490 [0.466, 0.522] | 0.762 [0.753, 0.771] |
| six-head CNN, SGD, MGDA-LGN | 0.670 [0.656, 0.683] | 0.453 [0.431, 0.485] | 0.731 [0.720, 0.743] |
| six-head CNN, SGD, SVD-PGA | 0.696 [0.686, 0.705] | 0.477 [0.456, 0.506] | 0.744 [0.736, 0.753] |
| six-head CNN, SGD, OSNMF-PGA | 0.693 [0.680, 0.706] | 0.479 [0.459, 0.508] | 0.742 [0.731, 0.752] |
| six-head CNN, SGD, UPGrad | 0.684 [0.669, 0.698] | 0.483 [0.462, 0.507] | 0.748 [0.738, 0.757] |
| six-head small ResNet, SGD, LS | 0.663 [0.650, 0.675] | 0.433 [0.410, 0.466] | 0.704 [0.693, 0.714] |
| six-head small ResNet, SGD, MGDA | 0.692 [0.678, 0.704] | 0.486 [0.464, 0.512] | 0.755 [0.745, 0.766] |
| six-head small ResNet, SGD, MGDA-GN | 0.683 [0.672, 0.694] | 0.488 [0.466, 0.517] | 0.743 [0.734, 0.751] |
| six-head small ResNet, SGD, MGDA-LN | 0.671 [0.655, 0.685] | 0.472 [0.444, 0.501] | 0.736 [0.725, 0.747] |
| six-head small ResNet, SGD, MGDA-LGN | 0.678 [0.666, 0.690] | 0.460 [0.437, 0.492] | 0.736 [0.724, 0.748] |
| six-head small ResNet, SGD, SVD-PGA | 0.700 [0.686, 0.714] | 0.476 [0.456, 0.504] | 0.752 [0.742, 0.762] |
| six-head small ResNet, SGD, OSNMF-PGA | pending (9 of 25 seed × fold files missing) |  |  |
| six-head small ResNet, SGD, UPGrad | pending (no choice recorded yet) |  |  |

## Red blotch, Baco

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.544 | 0.500 |
| *logistic regression* *(204 bands)* | 0.548 [0.489, 0.601] | 0.547 [0.501, 0.613] | 0.526 [0.453, 0.595] |
| *logistic regression* *(RGB)* | 0.559 [0.507, 0.614] | 0.548 [0.506, 0.611] | 0.522 [0.458, 0.590] |
| CNN, mean pool | 0.517 [0.465, 0.572] | 0.543 [0.502, 0.602] | 0.505 [0.443, 0.568] |
| small ResNet, mean pool | 0.498 [0.451, 0.545] | 0.529 [0.495, 0.584] | 0.491 [0.442, 0.541] |

## Red blotch, Chardonnay

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.352 | 0.500 |
| *logistic regression* *(204 bands)* | 0.597 [0.537, 0.656] | 0.467 [0.396, 0.550] | 0.566 [0.491, 0.637] |
| *logistic regression* *(RGB)* | 0.634 [0.575, 0.694] | 0.484 [0.419, 0.566] | 0.656 [0.589, 0.722] |
| CNN, mean pool | 0.554 [0.499, 0.612] | 0.484 [0.413, 0.564] | 0.545 [0.481, 0.605] |
| small ResNet, mean pool | 0.563 [0.511, 0.616] | 0.508 [0.438, 0.587] | 0.574 [0.517, 0.630] |

## Red blotch, Vidal

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.692 | 0.500 |
| *logistic regression* *(204 bands)* | 0.538 [0.476, 0.601] | 0.745 [0.702, 0.790] | 0.566 [0.492, 0.636] |
| *logistic regression* *(RGB)* | 0.528 [0.461, 0.589] | 0.793 [0.750, 0.833] | 0.607 [0.533, 0.674] |
| CNN, mean pool | 0.512 [0.464, 0.557] | 0.713 [0.683, 0.756] | 0.523 [0.473, 0.568] |
| small ResNet, mean pool | 0.502 [0.458, 0.545] | 0.716 [0.687, 0.757] | 0.533 [0.486, 0.578] |

## Red blotch, pooled, all 998 leaves

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.638 | 0.500 |
| *logistic regression* *(204 bands)* | 0.663 [0.643, 0.684] | 0.808 [0.792, 0.825] | 0.724 [0.705, 0.742] |
| *logistic regression* *(RGB)* | 0.641 [0.619, 0.664] | 0.792 [0.775, 0.811] | 0.683 [0.660, 0.706] |
| *variety-only rule* | 0.706 [0.706, 0.706] | 0.853 [0.853, 0.853] | 0.764 [0.764, 0.764] |
| CNN, mean pool | 0.682 [0.663, 0.700] | 0.833 [0.823, 0.844] | 0.745 [0.728, 0.761] |
| small ResNet, mean pool | 0.690 [0.671, 0.708] | 0.840 [0.829, 0.851] | 0.754 [0.737, 0.771] |
| six-head CNN, AdamW, LS | 0.695 [0.684, 0.707] | 0.852 [0.844, 0.860] | 0.761 [0.752, 0.770] |
| six-head CNN, AdamW, MGDA | 0.696 [0.683, 0.710] | 0.846 [0.838, 0.854] | 0.759 [0.749, 0.768] |
| six-head CNN, AdamW, MGDA-GN | 0.710 [0.697, 0.722] | 0.848 [0.843, 0.854] | 0.762 [0.753, 0.771] |
| six-head CNN, AdamW, MGDA-LN | 0.683 [0.671, 0.697] | 0.852 [0.845, 0.859] | 0.759 [0.748, 0.769] |
| six-head CNN, AdamW, MGDA-LGN | 0.685 [0.670, 0.700] | 0.855 [0.846, 0.864] | 0.760 [0.749, 0.771] |
| six-head CNN, AdamW, SVD-PGA | 0.706 [0.693, 0.718] | 0.860 [0.853, 0.867] | 0.767 [0.757, 0.777] |
| six-head CNN, AdamW, OSNMF-PGA | 0.702 [0.689, 0.715] | 0.856 [0.848, 0.868] | 0.769 [0.758, 0.779] |
| six-head CNN, AdamW, UPGrad | 0.690 [0.676, 0.703] | 0.854 [0.847, 0.862] | 0.757 [0.748, 0.765] |
| six-head small ResNet, AdamW, LS | 0.692 [0.681, 0.704] | 0.849 [0.843, 0.856] | 0.759 [0.750, 0.768] |
| six-head small ResNet, AdamW, MGDA | 0.682 [0.668, 0.695] | 0.840 [0.833, 0.847] | 0.745 [0.735, 0.756] |
| six-head small ResNet, AdamW, MGDA-GN | 0.699 [0.683, 0.715] | 0.856 [0.848, 0.864] | 0.768 [0.758, 0.777] |
| six-head small ResNet, AdamW, MGDA-LN | 0.688 [0.677, 0.698] | 0.847 [0.841, 0.854] | 0.759 [0.750, 0.767] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.691 [0.675, 0.707] | 0.847 [0.838, 0.857] | 0.760 [0.748, 0.772] |
| six-head small ResNet, AdamW, SVD-PGA | 0.674 [0.658, 0.689] | 0.850 [0.843, 0.858] | 0.752 [0.743, 0.762] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.686 [0.669, 0.703] | 0.848 [0.841, 0.856] | 0.749 [0.738, 0.759] |
| six-head small ResNet, AdamW, UPGrad | 0.691 [0.678, 0.705] | 0.848 [0.841, 0.856] | 0.767 [0.756, 0.777] |
| six-head CNN, SGD, LS | 0.698 [0.685, 0.711] | 0.848 [0.840, 0.857] | 0.762 [0.753, 0.772] |
| six-head CNN, SGD, MGDA | 0.694 [0.681, 0.707] | 0.840 [0.833, 0.848] | 0.750 [0.738, 0.761] |
| six-head CNN, SGD, MGDA-GN | 0.676 [0.664, 0.690] | 0.843 [0.834, 0.853] | 0.755 [0.745, 0.765] |
| six-head CNN, SGD, MGDA-LN | 0.686 [0.674, 0.699] | 0.842 [0.834, 0.852] | 0.748 [0.737, 0.758] |
| six-head CNN, SGD, MGDA-LGN | 0.703 [0.690, 0.717] | 0.845 [0.838, 0.852] | 0.758 [0.749, 0.767] |
| six-head CNN, SGD, SVD-PGA | 0.689 [0.673, 0.706] | 0.850 [0.842, 0.861] | 0.759 [0.748, 0.770] |
| six-head CNN, SGD, OSNMF-PGA | 0.691 [0.678, 0.703] | 0.845 [0.838, 0.855] | 0.763 [0.753, 0.772] |
| six-head CNN, SGD, UPGrad | 0.690 [0.680, 0.701] | 0.846 [0.839, 0.854] | 0.754 [0.744, 0.763] |
| six-head small ResNet, SGD, LS | 0.697 [0.684, 0.710] | 0.854 [0.848, 0.861] | 0.763 [0.753, 0.771] |
| six-head small ResNet, SGD, MGDA | 0.691 [0.679, 0.703] | 0.846 [0.839, 0.853] | 0.761 [0.752, 0.771] |
| six-head small ResNet, SGD, MGDA-GN | 0.689 [0.677, 0.701] | 0.849 [0.842, 0.856] | 0.751 [0.742, 0.759] |
| six-head small ResNet, SGD, MGDA-LN | 0.684 [0.669, 0.698] | 0.848 [0.839, 0.857] | 0.755 [0.742, 0.766] |
| six-head small ResNet, SGD, MGDA-LGN | 0.688 [0.673, 0.703] | 0.847 [0.838, 0.859] | 0.758 [0.745, 0.771] |
| six-head small ResNet, SGD, SVD-PGA | 0.689 [0.676, 0.701] | 0.845 [0.838, 0.852] | 0.754 [0.745, 0.763] |
| six-head small ResNet, SGD, OSNMF-PGA | pending (13 of 25 seed × fold files missing) |  |  |
| six-head small ResNet, SGD, UPGrad | pending (no choice recorded yet) |  |  |

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal)

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |
| *logistic regression* *(204 bands)* | 0.580 [0.557, 0.605] | 0.646 [0.618, 0.679] | 0.638 [0.614, 0.662] |
| *logistic regression* *(RGB)* | 0.610 [0.588, 0.633] | 0.663 [0.635, 0.692] | 0.651 [0.628, 0.672] |
| *variety-only rule* | 0.619 [0.619, 0.619] | 0.650 [0.650, 0.650] | 0.650 [0.650, 0.650] |
| CNN, mean pool | 0.604 [0.582, 0.626] | 0.637 [0.611, 0.666] | 0.629 [0.608, 0.651] |
| small ResNet, mean pool | 0.598 [0.574, 0.623] | 0.639 [0.615, 0.669] | 0.645 [0.624, 0.666] |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998)

| method (tuned per fold) | bal. acc. [95% CI] | AUPRC [95% CI] | AUC [95% CI] |
|---|---|---|---|
| *chance* | 0.500 | 0.529 | 0.500 |
| *logistic regression* *(204 bands)* | 0.590 [0.566, 0.615] | 0.640 [0.616, 0.670] | 0.634 [0.611, 0.658] |
| *logistic regression* *(RGB)* | 0.585 [0.559, 0.611] | 0.637 [0.607, 0.670] | 0.615 [0.587, 0.642] |
| *variety-only rule* | 0.609 [0.609, 0.609] | 0.647 [0.647, 0.647] | 0.645 [0.645, 0.645] |
| CNN, mean pool | 0.597 [0.575, 0.621] | 0.636 [0.614, 0.667] | 0.642 [0.619, 0.667] |
| small ResNet, mean pool | 0.601 [0.579, 0.625] | 0.648 [0.622, 0.681] | 0.651 [0.626, 0.675] |
| six-head CNN, AdamW, LS | 0.593 [0.578, 0.608] | 0.649 [0.628, 0.671] | 0.649 [0.636, 0.662] |
| six-head CNN, AdamW, MGDA | 0.611 [0.593, 0.628] | 0.637 [0.619, 0.659] | 0.650 [0.637, 0.664] |
| six-head CNN, AdamW, MGDA-GN | 0.614 [0.598, 0.630] | 0.632 [0.620, 0.649] | 0.649 [0.636, 0.663] |
| six-head CNN, AdamW, MGDA-LN | 0.589 [0.572, 0.605] | 0.644 [0.623, 0.666] | 0.643 [0.628, 0.658] |
| six-head CNN, AdamW, MGDA-LGN | 0.581 [0.562, 0.599] | 0.634 [0.613, 0.662] | 0.642 [0.624, 0.659] |
| six-head CNN, AdamW, SVD-PGA | 0.604 [0.588, 0.620] | 0.662 [0.642, 0.687] | 0.656 [0.641, 0.671] |
| six-head CNN, AdamW, OSNMF-PGA | 0.598 [0.581, 0.614] | 0.662 [0.643, 0.683] | 0.655 [0.638, 0.672] |
| six-head CNN, AdamW, UPGrad | 0.581 [0.566, 0.597] | 0.632 [0.616, 0.653] | 0.639 [0.625, 0.652] |
| six-head small ResNet, AdamW, LS | 0.595 [0.581, 0.610] | 0.640 [0.620, 0.665] | 0.642 [0.628, 0.656] |
| six-head small ResNet, AdamW, MGDA | 0.595 [0.579, 0.611] | 0.620 [0.602, 0.642] | 0.623 [0.607, 0.639] |
| six-head small ResNet, AdamW, MGDA-GN | 0.607 [0.587, 0.628] | 0.649 [0.631, 0.672] | 0.656 [0.641, 0.671] |
| six-head small ResNet, AdamW, MGDA-LN | 0.574 [0.560, 0.587] | 0.634 [0.617, 0.657] | 0.642 [0.627, 0.655] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.591 [0.572, 0.610] | 0.644 [0.623, 0.669] | 0.649 [0.631, 0.667] |
| six-head small ResNet, AdamW, SVD-PGA | 0.567 [0.547, 0.585] | 0.625 [0.607, 0.647] | 0.628 [0.613, 0.642] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.589 [0.570, 0.607] | 0.650 [0.631, 0.670] | 0.638 [0.623, 0.651] |
| six-head small ResNet, AdamW, UPGrad | 0.587 [0.569, 0.604] | 0.650 [0.629, 0.677] | 0.656 [0.641, 0.672] |
| six-head CNN, SGD, LS | 0.595 [0.580, 0.612] | 0.641 [0.623, 0.663] | 0.651 [0.637, 0.665] |
| six-head CNN, SGD, MGDA | 0.600 [0.585, 0.616] | 0.637 [0.620, 0.659] | 0.636 [0.621, 0.651] |
| six-head CNN, SGD, MGDA-GN | 0.556 [0.541, 0.571] | 0.624 [0.610, 0.645] | 0.642 [0.629, 0.656] |
| six-head CNN, SGD, MGDA-LN | 0.582 [0.567, 0.598] | 0.612 [0.594, 0.637] | 0.626 [0.611, 0.641] |
| six-head CNN, SGD, MGDA-LGN | 0.616 [0.600, 0.632] | 0.644 [0.625, 0.666] | 0.646 [0.633, 0.659] |
| six-head CNN, SGD, SVD-PGA | 0.599 [0.579, 0.618] | 0.654 [0.636, 0.678] | 0.649 [0.634, 0.664] |
| six-head CNN, SGD, OSNMF-PGA | 0.593 [0.579, 0.608] | 0.655 [0.638, 0.676] | 0.661 [0.648, 0.673] |
| six-head CNN, SGD, UPGrad | 0.597 [0.584, 0.612] | 0.632 [0.614, 0.658] | 0.638 [0.623, 0.653] |
| six-head small ResNet, SGD, LS | 0.602 [0.587, 0.618] | 0.653 [0.636, 0.673] | 0.652 [0.639, 0.665] |
| six-head small ResNet, SGD, MGDA | 0.597 [0.584, 0.611] | 0.636 [0.617, 0.658] | 0.650 [0.636, 0.663] |
| six-head small ResNet, SGD, MGDA-GN | 0.577 [0.562, 0.592] | 0.623 [0.608, 0.643] | 0.630 [0.617, 0.642] |
| six-head small ResNet, SGD, MGDA-LN | 0.579 [0.560, 0.597] | 0.634 [0.611, 0.662] | 0.637 [0.620, 0.655] |
| six-head small ResNet, SGD, MGDA-LGN | 0.590 [0.573, 0.608] | 0.649 [0.629, 0.675] | 0.650 [0.632, 0.667] |
| six-head small ResNet, SGD, SVD-PGA | 0.577 [0.561, 0.595] | 0.637 [0.622, 0.655] | 0.633 [0.620, 0.646] |
| six-head small ResNet, SGD, OSNMF-PGA | pending (13 of 25 seed × fold files missing) |  |  |
| six-head small ResNet, SGD, UPGrad | pending (no choice recorded yet) |  |  |
