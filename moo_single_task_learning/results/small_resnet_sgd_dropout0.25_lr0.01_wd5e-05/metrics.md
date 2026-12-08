# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.912 [0.902, 0.923] |
| six-head small ResNet, SGD, MGDA | 0.889 [0.875, 0.903] |
| six-head small ResNet, SGD, MGDA-GN | 0.824 [0.808, 0.841] |
| six-head small ResNet, SGD, MGDA-LN | 0.840 [0.824, 0.856] |
| six-head small ResNet, SGD, MGDA-LGN | 0.860 [0.846, 0.874] |
| six-head small ResNet, SGD, SVD-PGA | 0.832 [0.814, 0.848] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.838 [0.822, 0.854] |
| six-head small ResNet, SGD, UPGrad | 0.882 [0.869, 0.895] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.968 | 0.876 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.912 | 0.934 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.976 | 0.961 |
| six-head small ResNet, SGD, LS | Vidal | 0.792 | 0.876 |
| six-head small ResNet, SGD, MGDA | Baco | 0.960 | 0.930 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.876 | 0.842 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.980 | 0.953 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.740 | 0.822 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.883 | 1.000 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.940 | 0.655 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.860 | 0.968 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.612 | 0.773 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.931 | 0.920 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.776 | 0.779 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.872 | 0.897 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.780 | 0.765 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.948 | 0.992 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.780 | 0.799 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.908 | 0.966 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.804 | 0.713 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.931 | 0.967 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.784 | 0.715 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.920 | 0.958 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.692 | 0.706 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.883 | 0.995 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.876 | 0.704 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.900 | 0.983 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.692 | 0.727 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.992 | 0.992 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.868 | 0.819 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.876 | 0.978 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.792 | 0.759 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 240 | 0 | 4 | 4 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 228 | 4 | 18 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 0 | 244 | 6 |
| six-head small ResNet, SGD, LS | Vidal | 34 | 16 | 2 | 198 |
| six-head small ResNet, SGD, MGDA | Baco | 238 | 0 | 0 | 10 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 2 | 219 | 3 | 26 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 1 | 245 | 4 |
| six-head small ResNet, SGD, MGDA | Vidal | 16 | 40 | 9 | 185 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 219 | 0 | 2 | 27 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 235 | 2 | 13 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 30 | 215 | 5 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0 | 94 | 3 | 153 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 231 | 0 | 3 | 14 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 194 | 14 | 42 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 28 | 218 | 4 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 20 | 27 | 8 | 195 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 235 | 0 | 4 | 9 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 2 | 195 | 4 | 49 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 227 | 23 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0 | 49 | 0 | 201 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 231 | 0 | 0 | 17 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 196 | 6 | 48 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 13 | 230 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 8 | 65 | 4 | 173 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 219 | 0 | 0 | 29 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 219 | 3 | 28 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 17 | 225 | 8 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 75 | 1 | 173 |
| six-head small ResNet, SGD, UPGrad | Baco | 246 | 0 | 1 | 1 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 217 | 2 | 31 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 219 | 31 |
| six-head small ResNet, SGD, UPGrad | Vidal | 2 | 48 | 2 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.548 [0.533, 0.561] | 0.757 [0.733, 0.780] | 0.440 [0.424, 0.456] | 0.412 [0.400, 0.422] | 0.533 [0.519, 0.547] |
| six-head small ResNet, SGD, MGDA | 0.619 [0.600, 0.636] | 0.471 [0.439, 0.502] | 0.696 [0.675, 0.716] | 0.444 [0.420, 0.467] | 0.457 [0.432, 0.482] |
| six-head small ResNet, SGD, MGDA-GN | 0.627 [0.611, 0.642] | 0.600 [0.569, 0.631] | 0.641 [0.625, 0.659] | 0.464 [0.446, 0.481] | 0.523 [0.502, 0.543] |
| six-head small ResNet, SGD, MGDA-LN | 0.662 [0.650, 0.674] | 0.592 [0.573, 0.612] | 0.698 [0.682, 0.714] | 0.503 [0.488, 0.519] | 0.544 [0.528, 0.558] |
| six-head small ResNet, SGD, MGDA-LGN | 0.563 [0.543, 0.582] | 0.596 [0.561, 0.627] | 0.546 [0.521, 0.572] | 0.404 [0.385, 0.422] | 0.482 [0.459, 0.503] |
| six-head small ResNet, SGD, SVD-PGA | 0.587 [0.570, 0.604] | 0.745 [0.718, 0.773] | 0.505 [0.483, 0.527] | 0.438 [0.424, 0.453] | 0.552 [0.534, 0.570] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.579 [0.561, 0.596] | 0.706 [0.678, 0.733] | 0.513 [0.491, 0.535] | 0.429 [0.414, 0.443] | 0.533 [0.516, 0.551] |
| six-head small ResNet, SGD, UPGrad | 0.611 [0.596, 0.626] | 0.624 [0.596, 0.655] | 0.604 [0.588, 0.621] | 0.449 [0.434, 0.465] | 0.522 [0.503, 0.542] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 193 | 62 | 276 | 217 |
| six-head small ResNet, SGD, MGDA | 120 | 135 | 150 | 343 |
| six-head small ResNet, SGD, MGDA-GN | 153 | 102 | 177 | 316 |
| six-head small ResNet, SGD, MGDA-LN | 151 | 104 | 149 | 344 |
| six-head small ResNet, SGD, MGDA-LGN | 152 | 103 | 224 | 269 |
| six-head small ResNet, SGD, SVD-PGA | 190 | 65 | 244 | 249 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 75 | 240 | 253 |
| six-head small ResNet, SGD, UPGrad | 159 | 96 | 195 | 298 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.559 [0.541, 0.576] | 0.758 [0.734, 0.781] | 0.491 [0.469, 0.512] | 0.339 [0.327, 0.351] | 0.469 [0.454, 0.483] |
| six-head small ResNet, SGD, MGDA | 0.664 [0.648, 0.680] | 0.469 [0.438, 0.496] | 0.732 [0.713, 0.751] | 0.376 [0.353, 0.399] | 0.417 [0.392, 0.440] |
| six-head small ResNet, SGD, MGDA-GN | 0.714 [0.702, 0.726] | 0.598 [0.566, 0.629] | 0.755 [0.743, 0.767] | 0.457 [0.439, 0.475] | 0.518 [0.497, 0.538] |
| six-head small ResNet, SGD, MGDA-LN | 0.703 [0.690, 0.715] | 0.590 [0.570, 0.605] | 0.743 [0.726, 0.759] | 0.442 [0.424, 0.458] | 0.505 [0.488, 0.520] |
| six-head small ResNet, SGD, MGDA-LGN | 0.622 [0.603, 0.641] | 0.594 [0.559, 0.629] | 0.632 [0.609, 0.655] | 0.358 [0.338, 0.376] | 0.446 [0.423, 0.468] |
| six-head small ResNet, SGD, SVD-PGA | 0.682 [0.667, 0.696] | 0.742 [0.711, 0.770] | 0.662 [0.644, 0.678] | 0.431 [0.416, 0.446] | 0.545 [0.527, 0.564] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.678 [0.665, 0.692] | 0.703 [0.672, 0.734] | 0.670 [0.655, 0.685] | 0.424 [0.408, 0.439] | 0.529 [0.510, 0.548] |
| six-head small ResNet, SGD, UPGrad | 0.690 [0.677, 0.703] | 0.621 [0.594, 0.652] | 0.714 [0.701, 0.728] | 0.429 [0.412, 0.445] | 0.507 [0.487, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 194 | 62 | 378 | 364 |
| six-head small ResNet, SGD, MGDA | 120 | 136 | 199 | 543 |
| six-head small ResNet, SGD, MGDA-GN | 153 | 103 | 182 | 560 |
| six-head small ResNet, SGD, MGDA-LN | 151 | 105 | 191 | 551 |
| six-head small ResNet, SGD, MGDA-LGN | 152 | 104 | 273 | 469 |
| six-head small ResNet, SGD, SVD-PGA | 190 | 66 | 251 | 491 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 76 | 245 | 497 |
| six-head small ResNet, SGD, UPGrad | 159 | 97 | 212 | 530 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.676 [0.664, 0.688] | 0.637 [0.623, 0.653] | 0.745 [0.723, 0.767] | 0.815 [0.802, 0.829] | 0.715 [0.704, 0.727] |
| six-head small ResNet, SGD, MGDA | 0.660 [0.649, 0.671] | 0.653 [0.639, 0.667] | 0.673 [0.657, 0.690] | 0.779 [0.770, 0.790] | 0.711 [0.700, 0.721] |
| six-head small ResNet, SGD, MGDA-GN | 0.650 [0.639, 0.661] | 0.576 [0.562, 0.590] | 0.781 [0.762, 0.801] | 0.823 [0.809, 0.837] | 0.678 [0.667, 0.690] |
| six-head small ResNet, SGD, MGDA-LN | 0.665 [0.649, 0.680] | 0.630 [0.608, 0.650] | 0.729 [0.704, 0.753] | 0.804 [0.789, 0.818] | 0.706 [0.689, 0.721] |
| six-head small ResNet, SGD, MGDA-LGN | 0.661 [0.643, 0.678] | 0.662 [0.641, 0.684] | 0.659 [0.632, 0.684] | 0.774 [0.759, 0.789] | 0.714 [0.697, 0.730] |
| six-head small ResNet, SGD, SVD-PGA | 0.685 [0.671, 0.699] | 0.661 [0.644, 0.678] | 0.729 [0.704, 0.753] | 0.811 [0.797, 0.826] | 0.728 [0.715, 0.741] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.669 [0.657, 0.682] | 0.626 [0.611, 0.642] | 0.745 [0.723, 0.767] | 0.813 [0.800, 0.826] | 0.707 [0.695, 0.720] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.655, 0.680] | 0.619 [0.603, 0.634] | 0.756 [0.737, 0.776] | 0.817 [0.804, 0.830] | 0.704 [0.692, 0.717] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 406 | 231 | 92 | 269 |
| six-head small ResNet, SGD, MGDA | 416 | 221 | 118 | 243 |
| six-head small ResNet, SGD, MGDA-GN | 367 | 270 | 79 | 282 |
| six-head small ResNet, SGD, MGDA-LN | 401 | 236 | 98 | 263 |
| six-head small ResNet, SGD, MGDA-LGN | 422 | 215 | 123 | 238 |
| six-head small ResNet, SGD, SVD-PGA | 421 | 216 | 98 | 263 |
| six-head small ResNet, SGD, OSNMF-PGA | 399 | 238 | 92 | 269 |
| six-head small ResNet, SGD, UPGrad | 394 | 243 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.582 [0.566, 0.598] | 0.419 [0.396, 0.444] | 0.764 [0.741, 0.784] | 0.667 [0.643, 0.691] | 0.515 [0.493, 0.537] |
| six-head small ResNet, SGD, MGDA | 0.563 [0.549, 0.576] | 0.449 [0.427, 0.470] | 0.690 [0.673, 0.707] | 0.620 [0.603, 0.637] | 0.521 [0.502, 0.539] |
| six-head small ResNet, SGD, MGDA-GN | 0.548 [0.533, 0.563] | 0.323 [0.303, 0.346] | 0.801 [0.778, 0.821] | 0.646 [0.617, 0.674] | 0.431 [0.408, 0.456] |
| six-head small ResNet, SGD, MGDA-LN | 0.579 [0.559, 0.598] | 0.432 [0.399, 0.462] | 0.744 [0.719, 0.770] | 0.655 [0.627, 0.683] | 0.521 [0.491, 0.547] |
| six-head small ResNet, SGD, MGDA-LGN | 0.584 [0.565, 0.604] | 0.508 [0.477, 0.535] | 0.670 [0.645, 0.696] | 0.634 [0.611, 0.656] | 0.564 [0.539, 0.588] |
| six-head small ResNet, SGD, SVD-PGA | 0.596 [0.579, 0.615] | 0.462 [0.437, 0.490] | 0.747 [0.724, 0.773] | 0.673 [0.649, 0.698] | 0.548 [0.524, 0.572] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.572 [0.556, 0.588] | 0.402 [0.376, 0.427] | 0.764 [0.741, 0.787] | 0.657 [0.632, 0.682] | 0.498 [0.474, 0.521] |
| six-head small ResNet, SGD, UPGrad | 0.572 [0.556, 0.588] | 0.391 [0.366, 0.417] | 0.776 [0.756, 0.795] | 0.662 [0.638, 0.687] | 0.492 [0.468, 0.516] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 166 | 230 | 83 | 269 |
| six-head small ResNet, SGD, MGDA | 178 | 218 | 109 | 243 |
| six-head small ResNet, SGD, MGDA-GN | 128 | 268 | 70 | 282 |
| six-head small ResNet, SGD, MGDA-LN | 171 | 225 | 90 | 262 |
| six-head small ResNet, SGD, MGDA-LGN | 201 | 195 | 116 | 236 |
| six-head small ResNet, SGD, SVD-PGA | 183 | 213 | 89 | 263 |
| six-head small ResNet, SGD, OSNMF-PGA | 159 | 237 | 83 | 269 |
| six-head small ResNet, SGD, UPGrad | 155 | 241 | 79 | 273 |
