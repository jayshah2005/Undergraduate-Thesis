# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.477 [0.461, 0.493] |
| six-head small ResNet, SGD, MGDA | 0.846 [0.829, 0.864] |
| six-head small ResNet, SGD, MGDA-GN | 0.873 [0.857, 0.888] |
| six-head small ResNet, SGD, MGDA-LN | 0.876 [0.861, 0.891] |
| six-head small ResNet, SGD, MGDA-LGN | 0.859 [0.842, 0.875] |
| six-head small ResNet, SGD, SVD-PGA | 0.869 [0.854, 0.884] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.855 [0.841, 0.869] |
| six-head small ResNet, SGD, UPGrad | 0.877 [0.861, 0.893] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.835 | 0.501 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.404 | 0.449 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.360 | 0.566 |
| six-head small ResNet, SGD, LS | Vidal | 0.312 | 0.388 |
| six-head small ResNet, SGD, MGDA | Baco | 0.879 | 0.869 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.760 | 0.950 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.928 | 0.975 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.816 | 0.660 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.891 | 0.957 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.812 | 0.898 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.912 | 0.946 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.876 | 0.730 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.972 | 0.953 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.788 | 0.835 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.940 | 0.955 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.804 | 0.764 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.859 | 0.906 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.800 | 0.889 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.968 | 0.815 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.808 | 0.838 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.851 | 0.981 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.752 | 0.908 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.972 | 0.938 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.900 | 0.710 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.923 | 0.954 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.884 | 0.850 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.980 | 0.839 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.632 | 0.767 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.968 | 0.913 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.828 | 0.908 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.876 | 0.973 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.836 | 0.741 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 207 | 11 | 0 | 30 |
| six-head small ResNet, SGD, LS | Cab Franc | 49 | 101 | 56 | 44 |
| six-head small ResNet, SGD, LS | Chardonnay | 50 | 61 | 90 | 49 |
| six-head small ResNet, SGD, LS | Vidal | 107 | 52 | 13 | 78 |
| six-head small ResNet, SGD, MGDA | Baco | 218 | 0 | 0 | 30 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 190 | 3 | 57 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 0 | 232 | 18 |
| six-head small ResNet, SGD, MGDA | Vidal | 33 | 10 | 3 | 204 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 221 | 0 | 12 | 15 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 1 | 203 | 1 | 45 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 1 | 0 | 228 | 21 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 8 | 23 | 0 | 219 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 241 | 0 | 0 | 7 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 197 | 5 | 48 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 2 | 6 | 235 | 7 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 10 | 33 | 6 | 201 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 213 | 0 | 25 | 10 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 4 | 200 | 19 | 27 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 6 | 0 | 242 | 2 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 12 | 25 | 11 | 202 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 211 | 0 | 10 | 27 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 188 | 2 | 60 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 2 | 0 | 243 | 5 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 2 | 19 | 4 | 225 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 229 | 0 | 2 | 17 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 1 | 221 | 2 | 26 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 245 | 5 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 10 | 39 | 43 | 158 |
| six-head small ResNet, SGD, UPGrad | Baco | 240 | 0 | 4 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 1 | 207 | 2 | 40 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 2 | 219 | 29 |
| six-head small ResNet, SGD, UPGrad | Vidal | 22 | 19 | 0 | 209 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.515 [0.515, 0.515] | 0.671 [0.671, 0.671] | 0.434 [0.434, 0.434] | 0.380 [0.380, 0.380] | 0.485 [0.485, 0.485] |
| six-head small ResNet, SGD, MGDA | 0.556 [0.537, 0.576] | 0.624 [0.596, 0.651] | 0.521 [0.495, 0.548] | 0.403 [0.386, 0.420] | 0.489 [0.470, 0.508] |
| six-head small ResNet, SGD, MGDA-GN | 0.680 [0.668, 0.693] | 0.545 [0.518, 0.569] | 0.751 [0.738, 0.763] | 0.531 [0.513, 0.548] | 0.538 [0.518, 0.556] |
| six-head small ResNet, SGD, MGDA-LN | 0.622 [0.608, 0.635] | 0.627 [0.604, 0.651] | 0.619 [0.602, 0.635] | 0.460 [0.446, 0.473] | 0.531 [0.515, 0.547] |
| six-head small ResNet, SGD, MGDA-LGN | 0.580 [0.568, 0.592] | 0.651 [0.627, 0.675] | 0.544 [0.531, 0.556] | 0.425 [0.413, 0.436] | 0.514 [0.498, 0.529] |
| six-head small ResNet, SGD, SVD-PGA | 0.591 [0.578, 0.603] | 0.651 [0.627, 0.671] | 0.560 [0.546, 0.574] | 0.433 [0.421, 0.445] | 0.520 [0.505, 0.534] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.594 [0.579, 0.608] | 0.635 [0.612, 0.659] | 0.572 [0.554, 0.590] | 0.434 [0.420, 0.449] | 0.516 [0.500, 0.532] |
| six-head small ResNet, SGD, UPGrad | 0.578 [0.559, 0.594] | 0.576 [0.549, 0.600] | 0.578 [0.554, 0.600] | 0.414 [0.397, 0.430] | 0.482 [0.463, 0.499] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 84 | 279 | 214 |
| six-head small ResNet, SGD, MGDA | 159 | 96 | 236 | 257 |
| six-head small ResNet, SGD, MGDA-GN | 139 | 116 | 123 | 370 |
| six-head small ResNet, SGD, MGDA-LN | 160 | 95 | 188 | 305 |
| six-head small ResNet, SGD, MGDA-LGN | 166 | 89 | 225 | 268 |
| six-head small ResNet, SGD, SVD-PGA | 166 | 89 | 217 | 276 |
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 93 | 211 | 282 |
| six-head small ResNet, SGD, UPGrad | 147 | 108 | 208 | 285 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.486 [0.485, 0.488] | 0.668 [0.668, 0.668] | 0.423 [0.422, 0.426] | 0.285 [0.285, 0.286] | 0.400 [0.400, 0.401] |
| six-head small ResNet, SGD, MGDA | 0.643 [0.626, 0.659] | 0.621 [0.594, 0.648] | 0.651 [0.629, 0.671] | 0.380 [0.363, 0.398] | 0.472 [0.452, 0.490] |
| six-head small ResNet, SGD, MGDA-GN | 0.726 [0.714, 0.737] | 0.547 [0.520, 0.574] | 0.788 [0.775, 0.802] | 0.471 [0.452, 0.490] | 0.506 [0.485, 0.526] |
| six-head small ResNet, SGD, MGDA-LN | 0.690 [0.676, 0.702] | 0.625 [0.602, 0.648] | 0.713 [0.697, 0.729] | 0.429 [0.413, 0.445] | 0.509 [0.491, 0.525] |
| six-head small ResNet, SGD, MGDA-LGN | 0.568 [0.555, 0.582] | 0.652 [0.625, 0.680] | 0.539 [0.523, 0.557] | 0.328 [0.316, 0.339] | 0.437 [0.421, 0.452] |
| six-head small ResNet, SGD, SVD-PGA | 0.691 [0.681, 0.700] | 0.648 [0.625, 0.668] | 0.706 [0.697, 0.716] | 0.432 [0.420, 0.444] | 0.519 [0.503, 0.532] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.679 [0.666, 0.692] | 0.633 [0.609, 0.656] | 0.695 [0.679, 0.712] | 0.418 [0.402, 0.432] | 0.503 [0.485, 0.519] |
| six-head small ResNet, SGD, UPGrad | 0.650 [0.633, 0.665] | 0.574 [0.547, 0.598] | 0.677 [0.655, 0.695] | 0.380 [0.361, 0.397] | 0.457 [0.438, 0.476] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 85 | 428 | 314 |
| six-head small ResNet, SGD, MGDA | 159 | 97 | 259 | 483 |
| six-head small ResNet, SGD, MGDA-GN | 140 | 116 | 157 | 585 |
| six-head small ResNet, SGD, MGDA-LN | 160 | 96 | 213 | 529 |
| six-head small ResNet, SGD, MGDA-LGN | 167 | 89 | 342 | 400 |
| six-head small ResNet, SGD, SVD-PGA | 166 | 90 | 218 | 524 |
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 94 | 226 | 516 |
| six-head small ResNet, SGD, UPGrad | 147 | 109 | 240 | 502 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.554 [0.538, 0.570] | 0.523 [0.501, 0.543] | 0.609 [0.584, 0.632] | 0.703 [0.687, 0.718] | 0.599 [0.581, 0.616] |
| six-head small ResNet, SGD, MGDA | 0.640 [0.623, 0.657] | 0.548 [0.526, 0.568] | 0.803 [0.776, 0.828] | 0.831 [0.811, 0.851] | 0.660 [0.642, 0.679] |
| six-head small ResNet, SGD, MGDA-GN | 0.687 [0.672, 0.702] | 0.710 [0.694, 0.727] | 0.648 [0.620, 0.676] | 0.781 [0.767, 0.795] | 0.743 [0.731, 0.756] |
| six-head small ResNet, SGD, MGDA-LN | 0.666 [0.654, 0.679] | 0.637 [0.620, 0.653] | 0.717 [0.701, 0.737] | 0.799 [0.788, 0.812] | 0.709 [0.696, 0.722] |
| six-head small ResNet, SGD, MGDA-LGN | 0.663 [0.650, 0.676] | 0.661 [0.644, 0.677] | 0.668 [0.645, 0.690] | 0.778 [0.766, 0.791] | 0.715 [0.702, 0.727] |
| six-head small ResNet, SGD, SVD-PGA | 0.675 [0.661, 0.689] | 0.677 [0.661, 0.692] | 0.673 [0.645, 0.698] | 0.785 [0.771, 0.800] | 0.727 [0.715, 0.740] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.664 [0.650, 0.678] | 0.655 [0.639, 0.672] | 0.681 [0.657, 0.706] | 0.784 [0.771, 0.797] | 0.713 [0.701, 0.726] |
| six-head small ResNet, SGD, UPGrad | 0.674 [0.657, 0.690] | 0.708 [0.688, 0.725] | 0.615 [0.582, 0.648] | 0.764 [0.749, 0.781] | 0.735 [0.721, 0.748] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 333 | 304 | 141 | 220 |
| six-head small ResNet, SGD, MGDA | 349 | 288 | 71 | 290 |
| six-head small ResNet, SGD, MGDA-GN | 452 | 185 | 127 | 234 |
| six-head small ResNet, SGD, MGDA-LN | 406 | 231 | 102 | 259 |
| six-head small ResNet, SGD, MGDA-LGN | 421 | 216 | 120 | 241 |
| six-head small ResNet, SGD, SVD-PGA | 431 | 206 | 118 | 243 |
| six-head small ResNet, SGD, OSNMF-PGA | 417 | 220 | 115 | 246 |
| six-head small ResNet, SGD, UPGrad | 451 | 186 | 139 | 222 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.540 [0.520, 0.559] | 0.477 [0.449, 0.505] | 0.611 [0.588, 0.634] | 0.580 [0.558, 0.600] | 0.524 [0.500, 0.546] |
| six-head small ResNet, SGD, MGDA | 0.561 [0.543, 0.580] | 0.336 [0.311, 0.364] | 0.815 [0.787, 0.844] | 0.672 [0.634, 0.709] | 0.448 [0.419, 0.476] |
| six-head small ResNet, SGD, MGDA-GN | 0.599 [0.580, 0.618] | 0.540 [0.515, 0.566] | 0.665 [0.636, 0.693] | 0.645 [0.623, 0.667] | 0.588 [0.567, 0.609] |
| six-head small ResNet, SGD, MGDA-LN | 0.572 [0.556, 0.588] | 0.427 [0.404, 0.452] | 0.736 [0.716, 0.756] | 0.645 [0.622, 0.668] | 0.514 [0.492, 0.536] |
| six-head small ResNet, SGD, MGDA-LGN | 0.578 [0.561, 0.592] | 0.485 [0.462, 0.508] | 0.682 [0.659, 0.705] | 0.632 [0.611, 0.650] | 0.549 [0.528, 0.567] |
| six-head small ResNet, SGD, SVD-PGA | 0.582 [0.563, 0.599] | 0.485 [0.460, 0.508] | 0.690 [0.662, 0.716] | 0.638 [0.613, 0.661] | 0.551 [0.528, 0.572] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.579 [0.563, 0.595] | 0.472 [0.449, 0.495] | 0.699 [0.676, 0.724] | 0.638 [0.617, 0.660] | 0.543 [0.522, 0.563] |
| six-head small ResNet, SGD, UPGrad | 0.584 [0.563, 0.606] | 0.543 [0.515, 0.571] | 0.631 [0.597, 0.662] | 0.623 [0.599, 0.647] | 0.580 [0.556, 0.603] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 189 | 207 | 137 | 215 |
| six-head small ResNet, SGD, MGDA | 133 | 263 | 65 | 287 |
| six-head small ResNet, SGD, MGDA-GN | 214 | 182 | 118 | 234 |
| six-head small ResNet, SGD, MGDA-LN | 169 | 227 | 93 | 259 |
| six-head small ResNet, SGD, MGDA-LGN | 192 | 204 | 112 | 240 |
| six-head small ResNet, SGD, SVD-PGA | 192 | 204 | 109 | 243 |
| six-head small ResNet, SGD, OSNMF-PGA | 187 | 209 | 106 | 246 |
| six-head small ResNet, SGD, UPGrad | 215 | 181 | 130 | 222 |
