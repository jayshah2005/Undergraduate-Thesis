# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.892 [0.878, 0.905] |
| six-head CNN, SGD, MGDA | 0.860 [0.846, 0.874] |
| six-head CNN, SGD, MGDA-GN | 0.888 [0.873, 0.902] |
| six-head CNN, SGD, MGDA-LN | 0.889 [0.876, 0.902] |
| six-head CNN, SGD, MGDA-LGN | 0.871 [0.856, 0.885] |
| six-head CNN, SGD, SVD-PGA | 0.882 [0.868, 0.895] |
| six-head CNN, SGD, OSNMF-PGA | 0.886 [0.872, 0.900] |
| six-head CNN, SGD, UPGrad | 0.894 [0.882, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.903 | 0.982 |
| six-head CNN, SGD, LS | Cab Franc | 0.888 | 0.816 |
| six-head CNN, SGD, LS | Chardonnay | 0.972 | 0.957 |
| six-head CNN, SGD, LS | Vidal | 0.804 | 0.824 |
| six-head CNN, SGD, MGDA | Baco | 0.988 | 1.000 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.884 | 0.720 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.904 | 0.946 |
| six-head CNN, SGD, MGDA | Vidal | 0.664 | 0.802 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.972 | 0.996 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.816 | 0.823 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.944 | 0.971 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.820 | 0.774 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.980 | 0.980 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.820 | 0.801 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.976 | 0.942 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.780 | 0.830 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.980 | 0.953 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.776 | 0.785 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.988 | 0.922 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.740 | 0.811 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.952 | 0.979 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.796 | 0.816 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.980 | 0.932 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.800 | 0.800 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 1.000 | 0.996 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.788 | 0.801 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.988 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.800 | 0.766 |
| six-head CNN, SGD, UPGrad | Baco | 0.972 | 0.996 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.852 | 0.804 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.960 | 0.960 |
| six-head CNN, SGD, UPGrad | Vidal | 0.792 | 0.822 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 224 | 5 | 6 | 13 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 222 | 1 | 27 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 4 | 243 | 3 |
| six-head CNN, SGD, LS | Vidal | 4 | 41 | 4 | 201 |
| six-head CNN, SGD, MGDA | Baco | 245 | 0 | 1 | 2 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 221 | 0 | 29 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 14 | 226 | 10 |
| six-head CNN, SGD, MGDA | Vidal | 0 | 72 | 12 | 166 |
| six-head CNN, SGD, MGDA-GN | Baco | 241 | 0 | 6 | 1 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 204 | 1 | 45 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 236 | 14 |
| six-head CNN, SGD, MGDA-GN | Vidal | 1 | 44 | 0 | 205 |
| six-head CNN, SGD, MGDA-LN | Baco | 243 | 0 | 0 | 5 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 205 | 15 | 30 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 1 | 0 | 244 | 5 |
| six-head CNN, SGD, MGDA-LN | Vidal | 4 | 51 | 0 | 195 |
| six-head CNN, SGD, MGDA-LGN | Baco | 243 | 0 | 0 | 5 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 194 | 21 | 35 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 12 | 53 | 0 | 185 |
| six-head CNN, SGD, SVD-PGA | Baco | 236 | 0 | 12 | 0 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 199 | 6 | 45 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, SVD-PGA | Vidal | 5 | 45 | 0 | 200 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 197 | 3 | 50 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 1 | 49 | 0 | 200 |
| six-head CNN, SGD, UPGrad | Baco | 241 | 0 | 7 | 0 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 213 | 3 | 34 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 1 | 240 | 9 |
| six-head CNN, SGD, UPGrad | Vidal | 1 | 51 | 0 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.590 [0.578, 0.602] | 0.737 [0.718, 0.757] | 0.513 [0.499, 0.529] | 0.439 [0.429, 0.449] | 0.551 [0.537, 0.562] |
| six-head CNN, SGD, MGDA | 0.606 [0.584, 0.627] | 0.690 [0.647, 0.729] | 0.562 [0.538, 0.586] | 0.449 [0.428, 0.469] | 0.544 [0.518, 0.569] |
| six-head CNN, SGD, MGDA-GN | 0.563 [0.548, 0.579] | 0.776 [0.753, 0.804] | 0.452 [0.432, 0.473] | 0.423 [0.412, 0.435] | 0.548 [0.533, 0.563] |
| six-head CNN, SGD, MGDA-LN | 0.607 [0.590, 0.623] | 0.737 [0.706, 0.769] | 0.540 [0.519, 0.560] | 0.453 [0.438, 0.468] | 0.561 [0.542, 0.579] |
| six-head CNN, SGD, MGDA-LGN | 0.555 [0.537, 0.572] | 0.780 [0.745, 0.816] | 0.438 [0.420, 0.458] | 0.418 [0.404, 0.432] | 0.544 [0.525, 0.563] |
| six-head CNN, SGD, SVD-PGA | 0.553 [0.537, 0.570] | 0.812 [0.780, 0.843] | 0.420 [0.402, 0.438] | 0.420 [0.408, 0.432] | 0.553 [0.536, 0.570] |
| six-head CNN, SGD, OSNMF-PGA | 0.599 [0.580, 0.618] | 0.827 [0.796, 0.859] | 0.481 [0.456, 0.505] | 0.452 [0.437, 0.467] | 0.584 [0.566, 0.603] |
| six-head CNN, SGD, UPGrad | 0.603 [0.587, 0.620] | 0.780 [0.753, 0.808] | 0.511 [0.491, 0.531] | 0.452 [0.439, 0.467] | 0.573 [0.556, 0.590] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 188 | 67 | 240 | 253 |
| six-head CNN, SGD, MGDA | 176 | 79 | 216 | 277 |
| six-head CNN, SGD, MGDA-GN | 198 | 57 | 270 | 223 |
| six-head CNN, SGD, MGDA-LN | 188 | 67 | 227 | 266 |
| six-head CNN, SGD, MGDA-LGN | 199 | 56 | 277 | 216 |
| six-head CNN, SGD, SVD-PGA | 207 | 48 | 286 | 207 |
| six-head CNN, SGD, OSNMF-PGA | 211 | 44 | 256 | 237 |
| six-head CNN, SGD, UPGrad | 199 | 56 | 241 | 252 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.682 [0.671, 0.692] | 0.734 [0.711, 0.754] | 0.664 [0.651, 0.677] | 0.430 [0.418, 0.442] | 0.543 [0.529, 0.555] |
| six-head CNN, SGD, MGDA | 0.695 [0.678, 0.713] | 0.688 [0.648, 0.730] | 0.698 [0.681, 0.716] | 0.440 [0.419, 0.462] | 0.537 [0.511, 0.562] |
| six-head CNN, SGD, MGDA-GN | 0.658 [0.645, 0.671] | 0.773 [0.746, 0.801] | 0.619 [0.604, 0.633] | 0.412 [0.399, 0.424] | 0.537 [0.522, 0.554] |
| six-head CNN, SGD, MGDA-LN | 0.700 [0.686, 0.713] | 0.734 [0.703, 0.766] | 0.689 [0.674, 0.702] | 0.449 [0.433, 0.464] | 0.557 [0.538, 0.575] |
| six-head CNN, SGD, MGDA-LGN | 0.636 [0.621, 0.651] | 0.777 [0.746, 0.812] | 0.588 [0.571, 0.604] | 0.394 [0.380, 0.408] | 0.523 [0.504, 0.541] |
| six-head CNN, SGD, SVD-PGA | 0.647 [0.633, 0.661] | 0.809 [0.777, 0.840] | 0.592 [0.577, 0.608] | 0.406 [0.393, 0.419] | 0.540 [0.523, 0.558] |
| six-head CNN, SGD, OSNMF-PGA | 0.688 [0.673, 0.704] | 0.824 [0.793, 0.855] | 0.642 [0.624, 0.659] | 0.442 [0.427, 0.458] | 0.576 [0.557, 0.595] |
| six-head CNN, SGD, UPGrad | 0.653 [0.640, 0.667] | 0.777 [0.750, 0.805] | 0.611 [0.596, 0.627] | 0.408 [0.395, 0.421] | 0.535 [0.518, 0.552] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 188 | 68 | 249 | 493 |
| six-head CNN, SGD, MGDA | 176 | 80 | 224 | 518 |
| six-head CNN, SGD, MGDA-GN | 198 | 58 | 283 | 459 |
| six-head CNN, SGD, MGDA-LN | 188 | 68 | 231 | 511 |
| six-head CNN, SGD, MGDA-LGN | 199 | 57 | 306 | 436 |
| six-head CNN, SGD, SVD-PGA | 207 | 49 | 303 | 439 |
| six-head CNN, SGD, OSNMF-PGA | 211 | 45 | 266 | 476 |
| six-head CNN, SGD, UPGrad | 199 | 57 | 289 | 453 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.697 [0.683, 0.709] | 0.678 [0.661, 0.694] | 0.731 [0.709, 0.753] | 0.817 [0.803, 0.829] | 0.741 [0.728, 0.753] |
| six-head CNN, SGD, MGDA | 0.684 [0.673, 0.695] | 0.659 [0.645, 0.672] | 0.729 [0.709, 0.748] | 0.811 [0.800, 0.822] | 0.727 [0.717, 0.737] |
| six-head CNN, SGD, MGDA-GN | 0.685 [0.675, 0.695] | 0.645 [0.634, 0.656] | 0.756 [0.740, 0.773] | 0.824 [0.814, 0.834] | 0.724 [0.715, 0.733] |
| six-head CNN, SGD, MGDA-LN | 0.685 [0.675, 0.695] | 0.653 [0.640, 0.666] | 0.742 [0.726, 0.759] | 0.817 [0.807, 0.827] | 0.726 [0.716, 0.735] |
| six-head CNN, SGD, MGDA-LGN | 0.689 [0.677, 0.700] | 0.667 [0.653, 0.680] | 0.729 [0.709, 0.748] | 0.813 [0.801, 0.824] | 0.733 [0.721, 0.744] |
| six-head CNN, SGD, SVD-PGA | 0.680 [0.666, 0.693] | 0.672 [0.655, 0.688] | 0.695 [0.673, 0.720] | 0.796 [0.782, 0.809] | 0.729 [0.715, 0.741] |
| six-head CNN, SGD, OSNMF-PGA | 0.671 [0.659, 0.684] | 0.683 [0.667, 0.699] | 0.651 [0.632, 0.670] | 0.775 [0.765, 0.786] | 0.726 [0.715, 0.738] |
| six-head CNN, SGD, UPGrad | 0.668 [0.655, 0.681] | 0.626 [0.611, 0.642] | 0.742 [0.720, 0.765] | 0.811 [0.797, 0.824] | 0.707 [0.694, 0.720] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 432 | 205 | 97 | 264 |
| six-head CNN, SGD, MGDA | 420 | 217 | 98 | 263 |
| six-head CNN, SGD, MGDA-GN | 411 | 226 | 88 | 273 |
| six-head CNN, SGD, MGDA-LN | 416 | 221 | 93 | 268 |
| six-head CNN, SGD, MGDA-LGN | 425 | 212 | 98 | 263 |
| six-head CNN, SGD, SVD-PGA | 428 | 209 | 110 | 251 |
| six-head CNN, SGD, OSNMF-PGA | 435 | 202 | 126 | 235 |
| six-head CNN, SGD, UPGrad | 399 | 238 | 93 | 268 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.611 [0.594, 0.627] | 0.490 [0.465, 0.513] | 0.747 [0.724, 0.770] | 0.686 [0.663, 0.709] | 0.571 [0.550, 0.592] |
| six-head CNN, SGD, MGDA | 0.591 [0.575, 0.606] | 0.452 [0.429, 0.475] | 0.747 [0.724, 0.767] | 0.668 [0.646, 0.688] | 0.539 [0.519, 0.559] |
| six-head CNN, SGD, MGDA-GN | 0.594 [0.582, 0.606] | 0.432 [0.414, 0.449] | 0.776 [0.759, 0.793] | 0.684 [0.665, 0.703] | 0.529 [0.513, 0.546] |
| six-head CNN, SGD, MGDA-LN | 0.596 [0.583, 0.610] | 0.449 [0.429, 0.470] | 0.761 [0.741, 0.778] | 0.679 [0.660, 0.698] | 0.541 [0.523, 0.559] |
| six-head CNN, SGD, MGDA-LGN | 0.602 [0.587, 0.616] | 0.472 [0.452, 0.492] | 0.747 [0.727, 0.767] | 0.678 [0.658, 0.698] | 0.557 [0.539, 0.574] |
| six-head CNN, SGD, SVD-PGA | 0.599 [0.582, 0.616] | 0.500 [0.477, 0.523] | 0.710 [0.688, 0.736] | 0.660 [0.639, 0.682] | 0.569 [0.549, 0.589] |
| six-head CNN, SGD, OSNMF-PGA | 0.580 [0.566, 0.595] | 0.505 [0.482, 0.528] | 0.665 [0.645, 0.685] | 0.629 [0.612, 0.647] | 0.560 [0.541, 0.579] |
| six-head CNN, SGD, UPGrad | 0.571 [0.553, 0.588] | 0.402 [0.376, 0.427] | 0.761 [0.739, 0.784] | 0.654 [0.627, 0.682] | 0.498 [0.472, 0.521] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 194 | 202 | 89 | 263 |
| six-head CNN, SGD, MGDA | 179 | 217 | 89 | 263 |
| six-head CNN, SGD, MGDA-GN | 171 | 225 | 79 | 273 |
| six-head CNN, SGD, MGDA-LN | 178 | 218 | 84 | 268 |
| six-head CNN, SGD, MGDA-LGN | 187 | 209 | 89 | 263 |
| six-head CNN, SGD, SVD-PGA | 198 | 198 | 102 | 250 |
| six-head CNN, SGD, OSNMF-PGA | 200 | 196 | 118 | 234 |
| six-head CNN, SGD, UPGrad | 159 | 237 | 84 | 268 |
