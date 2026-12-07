# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.886 [0.872, 0.900] |
| six-head CNN, SGD, MGDA | 0.835 [0.819, 0.851] |
| six-head CNN, SGD, MGDA-GN | 0.817 [0.802, 0.832] |
| six-head CNN, SGD, MGDA-LN | 0.865 [0.847, 0.882] |
| six-head CNN, SGD, MGDA-LGN | 0.877 [0.862, 0.892] |
| six-head CNN, SGD, SVD-PGA | 0.783 [0.770, 0.796] |
| six-head CNN, SGD, OSNMF-PGA | 0.787 [0.774, 0.799] |
| six-head CNN, SGD, UPGrad | 0.870 [0.857, 0.883] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.964 | 0.972 |
| six-head CNN, SGD, LS | Cab Franc | 0.872 | 0.801 |
| six-head CNN, SGD, LS | Chardonnay | 0.952 | 0.922 |
| six-head CNN, SGD, LS | Vidal | 0.756 | 0.851 |
| six-head CNN, SGD, MGDA | Baco | 0.911 | 0.970 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.824 | 0.715 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.944 | 0.971 |
| six-head CNN, SGD, MGDA | Vidal | 0.660 | 0.705 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.935 | 0.913 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.784 | 0.740 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.960 | 0.902 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.588 | 0.690 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.915 | 0.923 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.844 | 0.799 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.940 | 0.967 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.760 | 0.776 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.952 | 0.963 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.852 | 0.832 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.916 | 0.974 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.788 | 0.752 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.895 | 0.965 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.952 | 0.578 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.696 | 0.961 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.588 | 0.840 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.919 | 0.991 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.832 | 0.705 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.792 | 0.904 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.604 | 0.594 |
| six-head CNN, SGD, UPGrad | Baco | 0.968 | 0.952 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.820 | 0.847 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.888 | 0.987 |
| six-head CNN, SGD, UPGrad | Vidal | 0.804 | 0.720 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 239 | 0 | 8 | 1 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 218 | 3 | 29 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 9 | 238 | 3 |
| six-head CNN, SGD, LS | Vidal | 7 | 45 | 9 | 189 |
| six-head CNN, SGD, MGDA | Baco | 226 | 0 | 0 | 22 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 206 | 2 | 42 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 9 | 236 | 5 |
| six-head CNN, SGD, MGDA | Vidal | 7 | 73 | 5 | 165 |
| six-head CNN, SGD, MGDA-GN | Baco | 232 | 0 | 2 | 14 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 196 | 8 | 46 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 4 | 240 | 6 |
| six-head CNN, SGD, MGDA-GN | Vidal | 22 | 65 | 16 | 147 |
| six-head CNN, SGD, MGDA-LN | Baco | 227 | 0 | 3 | 18 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 6 | 211 | 1 | 32 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 1 | 9 | 235 | 5 |
| six-head CNN, SGD, MGDA-LN | Vidal | 12 | 44 | 4 | 190 |
| six-head CNN, SGD, MGDA-LGN | Baco | 236 | 0 | 0 | 12 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 213 | 2 | 35 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 3 | 229 | 18 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 9 | 40 | 4 | 197 |
| six-head CNN, SGD, SVD-PGA | Baco | 222 | 0 | 7 | 19 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 3 | 238 | 0 | 9 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 76 | 174 | 0 |
| six-head CNN, SGD, SVD-PGA | Vidal | 5 | 98 | 0 | 147 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 228 | 0 | 5 | 15 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 208 | 3 | 39 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 3 | 198 | 49 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 2 | 84 | 13 | 151 |
| six-head CNN, SGD, UPGrad | Baco | 240 | 1 | 0 | 7 |
| six-head CNN, SGD, UPGrad | Cab Franc | 1 | 205 | 0 | 44 |
| six-head CNN, SGD, UPGrad | Chardonnay | 1 | 0 | 222 | 27 |
| six-head CNN, SGD, UPGrad | Vidal | 10 | 36 | 3 | 201 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.634 [0.618, 0.650] | 0.690 [0.663, 0.718] | 0.604 [0.584, 0.625] | 0.474 [0.458, 0.491] | 0.562 [0.543, 0.581] |
| six-head CNN, SGD, MGDA | 0.564 [0.547, 0.582] | 0.502 [0.471, 0.529] | 0.596 [0.576, 0.617] | 0.391 [0.372, 0.410] | 0.440 [0.417, 0.461] |
| six-head CNN, SGD, MGDA-GN | 0.608 [0.595, 0.622] | 0.706 [0.682, 0.725] | 0.558 [0.542, 0.574] | 0.452 [0.440, 0.464] | 0.551 [0.537, 0.565] |
| six-head CNN, SGD, MGDA-LN | 0.604 [0.590, 0.618] | 0.678 [0.651, 0.706] | 0.566 [0.552, 0.580] | 0.447 [0.433, 0.459] | 0.539 [0.522, 0.555] |
| six-head CNN, SGD, MGDA-LGN | 0.580 [0.557, 0.602] | 0.722 [0.682, 0.765] | 0.507 [0.481, 0.533] | 0.431 [0.411, 0.450] | 0.540 [0.514, 0.564] |
| six-head CNN, SGD, SVD-PGA | 0.611 [0.600, 0.622] | 0.690 [0.667, 0.710] | 0.570 [0.558, 0.582] | 0.454 [0.443, 0.464] | 0.547 [0.534, 0.560] |
| six-head CNN, SGD, OSNMF-PGA | 0.627 [0.614, 0.640] | 0.733 [0.706, 0.761] | 0.572 [0.556, 0.588] | 0.470 [0.458, 0.483] | 0.573 [0.556, 0.589] |
| six-head CNN, SGD, UPGrad | 0.631 [0.619, 0.644] | 0.773 [0.745, 0.800] | 0.558 [0.544, 0.572] | 0.475 [0.463, 0.487] | 0.588 [0.573, 0.604] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 176 | 79 | 195 | 298 |
| six-head CNN, SGD, MGDA | 128 | 127 | 199 | 294 |
| six-head CNN, SGD, MGDA-GN | 180 | 75 | 218 | 275 |
| six-head CNN, SGD, MGDA-LN | 173 | 82 | 214 | 279 |
| six-head CNN, SGD, MGDA-LGN | 184 | 71 | 243 | 250 |
| six-head CNN, SGD, SVD-PGA | 176 | 79 | 212 | 281 |
| six-head CNN, SGD, OSNMF-PGA | 187 | 68 | 211 | 282 |
| six-head CNN, SGD, UPGrad | 197 | 58 | 218 | 275 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.715 [0.701, 0.729] | 0.688 [0.656, 0.715] | 0.725 [0.709, 0.740] | 0.463 [0.446, 0.482] | 0.553 [0.533, 0.574] |
| six-head CNN, SGD, MGDA | 0.623 [0.607, 0.638] | 0.500 [0.469, 0.531] | 0.666 [0.648, 0.682] | 0.340 [0.322, 0.359] | 0.405 [0.382, 0.426] |
| six-head CNN, SGD, MGDA-GN | 0.690 [0.678, 0.701] | 0.703 [0.680, 0.723] | 0.686 [0.671, 0.699] | 0.436 [0.422, 0.449] | 0.538 [0.522, 0.552] |
| six-head CNN, SGD, MGDA-LN | 0.668 [0.655, 0.680] | 0.676 [0.648, 0.699] | 0.666 [0.651, 0.681] | 0.411 [0.397, 0.424] | 0.511 [0.494, 0.527] |
| six-head CNN, SGD, MGDA-LGN | 0.673 [0.655, 0.690] | 0.719 [0.676, 0.758] | 0.658 [0.639, 0.678] | 0.420 [0.400, 0.439] | 0.530 [0.505, 0.555] |
| six-head CNN, SGD, SVD-PGA | 0.704 [0.695, 0.713] | 0.688 [0.664, 0.707] | 0.710 [0.701, 0.720] | 0.450 [0.439, 0.461] | 0.544 [0.530, 0.557] |
| six-head CNN, SGD, OSNMF-PGA | 0.716 [0.705, 0.727] | 0.730 [0.703, 0.758] | 0.712 [0.701, 0.722] | 0.466 [0.453, 0.479] | 0.569 [0.553, 0.585] |
| six-head CNN, SGD, UPGrad | 0.721 [0.711, 0.731] | 0.770 [0.742, 0.797] | 0.705 [0.695, 0.714] | 0.474 [0.462, 0.486] | 0.586 [0.571, 0.603] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 176 | 80 | 204 | 538 |
| six-head CNN, SGD, MGDA | 128 | 128 | 248 | 494 |
| six-head CNN, SGD, MGDA-GN | 180 | 76 | 233 | 509 |
| six-head CNN, SGD, MGDA-LN | 173 | 83 | 248 | 494 |
| six-head CNN, SGD, MGDA-LGN | 184 | 72 | 254 | 488 |
| six-head CNN, SGD, SVD-PGA | 176 | 80 | 215 | 527 |
| six-head CNN, SGD, OSNMF-PGA | 187 | 69 | 214 | 528 |
| six-head CNN, SGD, UPGrad | 197 | 59 | 219 | 523 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.647 [0.634, 0.661] | 0.565 [0.548, 0.582] | 0.792 [0.770, 0.814] | 0.828 [0.813, 0.844] | 0.672 [0.657, 0.686] |
| six-head CNN, SGD, MGDA | 0.685 [0.675, 0.695] | 0.675 [0.661, 0.688] | 0.704 [0.690, 0.720] | 0.801 [0.792, 0.810] | 0.733 [0.722, 0.742] |
| six-head CNN, SGD, MGDA-GN | 0.648 [0.635, 0.662] | 0.589 [0.571, 0.606] | 0.753 [0.731, 0.773] | 0.808 [0.794, 0.822] | 0.681 [0.668, 0.696] |
| six-head CNN, SGD, MGDA-LN | 0.676 [0.665, 0.686] | 0.630 [0.615, 0.642] | 0.759 [0.742, 0.778] | 0.822 [0.810, 0.834] | 0.713 [0.702, 0.723] |
| six-head CNN, SGD, MGDA-LGN | 0.676 [0.662, 0.690] | 0.655 [0.634, 0.673] | 0.715 [0.695, 0.737] | 0.802 [0.790, 0.814] | 0.721 [0.706, 0.735] |
| six-head CNN, SGD, SVD-PGA | 0.652 [0.640, 0.665] | 0.587 [0.573, 0.601] | 0.767 [0.745, 0.789] | 0.817 [0.802, 0.832] | 0.683 [0.671, 0.695] |
| six-head CNN, SGD, OSNMF-PGA | 0.665 [0.651, 0.679] | 0.633 [0.615, 0.650] | 0.723 [0.698, 0.745] | 0.801 [0.787, 0.816] | 0.707 [0.694, 0.720] |
| six-head CNN, SGD, UPGrad | 0.666 [0.654, 0.678] | 0.625 [0.609, 0.639] | 0.740 [0.717, 0.762] | 0.809 [0.796, 0.822] | 0.705 [0.693, 0.716] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 360 | 277 | 75 | 286 |
| six-head CNN, SGD, MGDA | 430 | 207 | 107 | 254 |
| six-head CNN, SGD, MGDA-GN | 375 | 262 | 89 | 272 |
| six-head CNN, SGD, MGDA-LN | 401 | 236 | 87 | 274 |
| six-head CNN, SGD, MGDA-LGN | 417 | 220 | 103 | 258 |
| six-head CNN, SGD, SVD-PGA | 374 | 263 | 84 | 277 |
| six-head CNN, SGD, OSNMF-PGA | 403 | 234 | 100 | 261 |
| six-head CNN, SGD, UPGrad | 398 | 239 | 94 | 267 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.548 [0.531, 0.566] | 0.316 [0.288, 0.341] | 0.810 [0.787, 0.832] | 0.651 [0.619, 0.685] | 0.425 [0.395, 0.453] |
| six-head CNN, SGD, MGDA | 0.594 [0.580, 0.607] | 0.480 [0.460, 0.500] | 0.722 [0.705, 0.739] | 0.660 [0.644, 0.676] | 0.556 [0.537, 0.573] |
| six-head CNN, SGD, MGDA-GN | 0.553 [0.537, 0.568] | 0.361 [0.338, 0.386] | 0.770 [0.747, 0.790] | 0.638 [0.613, 0.662] | 0.461 [0.438, 0.485] |
| six-head CNN, SGD, MGDA-LN | 0.580 [0.567, 0.594] | 0.407 [0.386, 0.427] | 0.776 [0.756, 0.795] | 0.671 [0.650, 0.692] | 0.506 [0.487, 0.525] |
| six-head CNN, SGD, MGDA-LGN | 0.587 [0.570, 0.604] | 0.460 [0.432, 0.487] | 0.730 [0.710, 0.750] | 0.657 [0.635, 0.678] | 0.541 [0.515, 0.564] |
| six-head CNN, SGD, SVD-PGA | 0.552 [0.536, 0.568] | 0.346 [0.323, 0.369] | 0.784 [0.761, 0.807] | 0.643 [0.615, 0.671] | 0.450 [0.427, 0.473] |
| six-head CNN, SGD, OSNMF-PGA | 0.568 [0.549, 0.587] | 0.414 [0.389, 0.442] | 0.741 [0.719, 0.764] | 0.643 [0.617, 0.670] | 0.504 [0.479, 0.530] |
| six-head CNN, SGD, UPGrad | 0.572 [0.556, 0.587] | 0.407 [0.384, 0.427] | 0.759 [0.739, 0.781] | 0.654 [0.631, 0.679] | 0.502 [0.480, 0.522] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 125 | 271 | 67 | 285 |
| six-head CNN, SGD, MGDA | 190 | 206 | 98 | 254 |
| six-head CNN, SGD, MGDA-GN | 143 | 253 | 81 | 271 |
| six-head CNN, SGD, MGDA-LN | 161 | 235 | 79 | 273 |
| six-head CNN, SGD, MGDA-LGN | 182 | 214 | 95 | 257 |
| six-head CNN, SGD, SVD-PGA | 137 | 259 | 76 | 276 |
| six-head CNN, SGD, OSNMF-PGA | 164 | 232 | 91 | 261 |
| six-head CNN, SGD, UPGrad | 161 | 235 | 85 | 267 |
