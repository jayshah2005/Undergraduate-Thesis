# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.855 [0.840, 0.869] |
| six-head CNN, SGD, MGDA | 0.839 [0.821, 0.856] |
| six-head CNN, SGD, MGDA-GN | 0.877 [0.864, 0.891] |
| six-head CNN, SGD, MGDA-LN | 0.828 [0.812, 0.843] |
| six-head CNN, SGD, MGDA-LGN | 0.838 [0.822, 0.854] |
| six-head CNN, SGD, SVD-PGA | 0.866 [0.850, 0.882] |
| six-head CNN, SGD, OSNMF-PGA | 0.870 [0.858, 0.882] |
| six-head CNN, SGD, UPGrad | 0.882 [0.868, 0.896] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.887 | 0.969 |
| six-head CNN, SGD, LS | Cab Franc | 0.764 | 0.816 |
| six-head CNN, SGD, LS | Chardonnay | 0.988 | 0.888 |
| six-head CNN, SGD, LS | Vidal | 0.780 | 0.753 |
| six-head CNN, SGD, MGDA | Baco | 0.944 | 0.987 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.716 | 0.737 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.940 | 0.967 |
| six-head CNN, SGD, MGDA | Vidal | 0.756 | 0.687 |
| six-head CNN, SGD, MGDA-GN | Baco | 1.000 | 0.961 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.796 | 0.790 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.968 | 0.964 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.744 | 0.785 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.915 | 0.901 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.720 | 0.896 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.856 | 0.934 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.820 | 0.649 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.891 | 0.987 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.772 | 0.769 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.856 | 0.870 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.832 | 0.751 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.992 | 0.969 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.724 | 0.830 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.976 | 0.917 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.772 | 0.742 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.976 | 0.931 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.768 | 0.842 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.922 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.784 | 0.778 |
| six-head CNN, SGD, UPGrad | Baco | 0.944 | 0.897 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.780 | 0.933 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.980 | 0.953 |
| six-head CNN, SGD, UPGrad | Vidal | 0.824 | 0.760 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 220 | 0 | 23 | 5 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 191 | 2 | 57 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 247 | 2 |
| six-head CNN, SGD, LS | Vidal | 7 | 42 | 6 | 195 |
| six-head CNN, SGD, MGDA | Baco | 234 | 0 | 0 | 14 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 179 | 8 | 63 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 5 | 235 | 9 |
| six-head CNN, SGD, MGDA | Vidal | 2 | 59 | 0 | 189 |
| six-head CNN, SGD, MGDA-GN | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 199 | 8 | 43 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA-GN | Vidal | 10 | 53 | 1 | 186 |
| six-head CNN, SGD, MGDA-LN | Baco | 227 | 0 | 15 | 6 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 180 | 0 | 70 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 1 | 214 | 35 |
| six-head CNN, SGD, MGDA-LN | Vidal | 25 | 20 | 0 | 205 |
| six-head CNN, SGD, MGDA-LGN | Baco | 221 | 0 | 23 | 4 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 193 | 8 | 49 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 3 | 17 | 214 | 16 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0 | 41 | 1 | 208 |
| six-head CNN, SGD, SVD-PGA | Baco | 246 | 0 | 1 | 1 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 181 | 9 | 60 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, SVD-PGA | Vidal | 8 | 37 | 12 | 193 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 242 | 0 | 6 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 192 | 14 | 44 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 238 | 12 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 18 | 36 | 0 | 196 |
| six-head CNN, SGD, UPGrad | Baco | 234 | 0 | 3 | 11 |
| six-head CNN, SGD, UPGrad | Cab Franc | 1 | 195 | 3 | 51 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 2 | 245 | 3 |
| six-head CNN, SGD, UPGrad | Vidal | 26 | 12 | 6 | 206 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.644 [0.628, 0.659] | 0.624 [0.600, 0.647] | 0.655 [0.635, 0.675] | 0.483 [0.465, 0.500] | 0.545 [0.526, 0.562] |
| six-head CNN, SGD, MGDA | 0.608 [0.594, 0.622] | 0.529 [0.506, 0.553] | 0.649 [0.633, 0.665] | 0.438 [0.422, 0.454] | 0.480 [0.461, 0.497] |
| six-head CNN, SGD, MGDA-GN | 0.598 [0.584, 0.611] | 0.667 [0.651, 0.682] | 0.562 [0.544, 0.580] | 0.440 [0.429, 0.452] | 0.530 [0.518, 0.542] |
| six-head CNN, SGD, MGDA-LN | 0.608 [0.594, 0.624] | 0.753 [0.722, 0.784] | 0.533 [0.515, 0.552] | 0.455 [0.441, 0.469] | 0.567 [0.548, 0.587] |
| six-head CNN, SGD, MGDA-LGN | 0.567 [0.549, 0.586] | 0.804 [0.769, 0.839] | 0.444 [0.424, 0.465] | 0.428 [0.415, 0.442] | 0.559 [0.540, 0.577] |
| six-head CNN, SGD, SVD-PGA | 0.604 [0.586, 0.623] | 0.729 [0.690, 0.769] | 0.540 [0.521, 0.560] | 0.450 [0.432, 0.467] | 0.557 [0.532, 0.580] |
| six-head CNN, SGD, OSNMF-PGA | 0.594 [0.576, 0.610] | 0.647 [0.616, 0.678] | 0.566 [0.546, 0.586] | 0.435 [0.418, 0.451] | 0.521 [0.499, 0.539] |
| six-head CNN, SGD, UPGrad | 0.575 [0.563, 0.587] | 0.741 [0.722, 0.757] | 0.489 [0.473, 0.505] | 0.429 [0.419, 0.438] | 0.543 [0.531, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 159 | 96 | 170 | 323 |
| six-head CNN, SGD, MGDA | 135 | 120 | 173 | 320 |
| six-head CNN, SGD, MGDA-GN | 170 | 85 | 216 | 277 |
| six-head CNN, SGD, MGDA-LN | 192 | 63 | 230 | 263 |
| six-head CNN, SGD, MGDA-LGN | 205 | 50 | 274 | 219 |
| six-head CNN, SGD, SVD-PGA | 186 | 69 | 227 | 266 |
| six-head CNN, SGD, OSNMF-PGA | 165 | 90 | 214 | 279 |
| six-head CNN, SGD, UPGrad | 189 | 66 | 252 | 241 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.727 [0.715, 0.740] | 0.621 [0.594, 0.645] | 0.764 [0.749, 0.779] | 0.476 [0.459, 0.494] | 0.539 [0.520, 0.557] |
| six-head CNN, SGD, MGDA | 0.691 [0.678, 0.703] | 0.527 [0.504, 0.551] | 0.748 [0.733, 0.761] | 0.419 [0.402, 0.437] | 0.467 [0.449, 0.485] |
| six-head CNN, SGD, MGDA-GN | 0.691 [0.680, 0.702] | 0.664 [0.645, 0.680] | 0.701 [0.686, 0.714] | 0.434 [0.421, 0.446] | 0.525 [0.512, 0.537] |
| six-head CNN, SGD, MGDA-LN | 0.696 [0.683, 0.710] | 0.750 [0.719, 0.785] | 0.678 [0.664, 0.691] | 0.445 [0.431, 0.461] | 0.559 [0.540, 0.579] |
| six-head CNN, SGD, MGDA-LGN | 0.654 [0.639, 0.669] | 0.801 [0.770, 0.832] | 0.604 [0.586, 0.621] | 0.411 [0.397, 0.425] | 0.543 [0.524, 0.561] |
| six-head CNN, SGD, SVD-PGA | 0.683 [0.667, 0.699] | 0.727 [0.688, 0.766] | 0.668 [0.652, 0.685] | 0.431 [0.413, 0.449] | 0.541 [0.518, 0.564] |
| six-head CNN, SGD, OSNMF-PGA | 0.687 [0.673, 0.700] | 0.645 [0.613, 0.676] | 0.702 [0.687, 0.716] | 0.427 [0.410, 0.444] | 0.514 [0.493, 0.534] |
| six-head CNN, SGD, UPGrad | 0.674 [0.664, 0.684] | 0.738 [0.719, 0.758] | 0.652 [0.639, 0.664] | 0.423 [0.412, 0.434] | 0.538 [0.525, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 159 | 97 | 175 | 567 |
| six-head CNN, SGD, MGDA | 135 | 121 | 187 | 555 |
| six-head CNN, SGD, MGDA-GN | 170 | 86 | 222 | 520 |
| six-head CNN, SGD, MGDA-LN | 192 | 64 | 239 | 503 |
| six-head CNN, SGD, MGDA-LGN | 205 | 51 | 294 | 448 |
| six-head CNN, SGD, SVD-PGA | 186 | 70 | 246 | 496 |
| six-head CNN, SGD, OSNMF-PGA | 165 | 91 | 221 | 521 |
| six-head CNN, SGD, UPGrad | 189 | 67 | 258 | 484 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.655 [0.641, 0.668] | 0.626 [0.611, 0.641] | 0.706 [0.681, 0.734] | 0.790 [0.775, 0.806] | 0.699 [0.686, 0.710] |
| six-head CNN, SGD, MGDA | 0.696 [0.679, 0.713] | 0.736 [0.717, 0.755] | 0.626 [0.596, 0.657] | 0.776 [0.762, 0.791] | 0.756 [0.741, 0.770] |
| six-head CNN, SGD, MGDA-GN | 0.674 [0.665, 0.683] | 0.617 [0.603, 0.630] | 0.776 [0.767, 0.784] | 0.829 [0.823, 0.835] | 0.707 [0.697, 0.717] |
| six-head CNN, SGD, MGDA-LN | 0.668 [0.656, 0.681] | 0.608 [0.592, 0.623] | 0.776 [0.756, 0.795] | 0.827 [0.814, 0.840] | 0.700 [0.688, 0.713] |
| six-head CNN, SGD, MGDA-LGN | 0.665 [0.653, 0.677] | 0.619 [0.604, 0.634] | 0.748 [0.729, 0.767] | 0.812 [0.800, 0.825] | 0.702 [0.691, 0.715] |
| six-head CNN, SGD, SVD-PGA | 0.663 [0.649, 0.677] | 0.623 [0.606, 0.642] | 0.734 [0.709, 0.759] | 0.805 [0.791, 0.820] | 0.703 [0.689, 0.717] |
| six-head CNN, SGD, OSNMF-PGA | 0.666 [0.654, 0.677] | 0.611 [0.595, 0.625] | 0.765 [0.748, 0.781] | 0.821 [0.808, 0.832] | 0.700 [0.688, 0.711] |
| six-head CNN, SGD, UPGrad | 0.663 [0.650, 0.676] | 0.606 [0.589, 0.622] | 0.765 [0.745, 0.787] | 0.820 [0.806, 0.834] | 0.697 [0.683, 0.709] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 399 | 238 | 106 | 255 |
| six-head CNN, SGD, MGDA | 469 | 168 | 135 | 226 |
| six-head CNN, SGD, MGDA-GN | 393 | 244 | 81 | 280 |
| six-head CNN, SGD, MGDA-LN | 387 | 250 | 81 | 280 |
| six-head CNN, SGD, MGDA-LGN | 394 | 243 | 91 | 270 |
| six-head CNN, SGD, SVD-PGA | 397 | 240 | 96 | 265 |
| six-head CNN, SGD, OSNMF-PGA | 389 | 248 | 85 | 276 |
| six-head CNN, SGD, UPGrad | 386 | 251 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.555 [0.537, 0.572] | 0.404 [0.381, 0.427] | 0.724 [0.696, 0.753] | 0.623 [0.595, 0.650] | 0.490 [0.467, 0.512] |
| six-head CNN, SGD, MGDA | 0.608 [0.586, 0.631] | 0.578 [0.548, 0.609] | 0.642 [0.611, 0.670] | 0.645 [0.622, 0.669] | 0.610 [0.586, 0.635] |
| six-head CNN, SGD, MGDA-GN | 0.582 [0.571, 0.592] | 0.394 [0.374, 0.414] | 0.793 [0.784, 0.801] | 0.681 [0.668, 0.695] | 0.499 [0.481, 0.517] |
| six-head CNN, SGD, MGDA-LN | 0.575 [0.559, 0.590] | 0.379 [0.356, 0.402] | 0.795 [0.775, 0.815] | 0.676 [0.650, 0.700] | 0.485 [0.462, 0.508] |
| six-head CNN, SGD, MGDA-LGN | 0.568 [0.552, 0.584] | 0.391 [0.366, 0.414] | 0.767 [0.747, 0.787] | 0.654 [0.630, 0.678] | 0.490 [0.466, 0.513] |
| six-head CNN, SGD, SVD-PGA | 0.574 [0.556, 0.590] | 0.417 [0.391, 0.442] | 0.750 [0.724, 0.773] | 0.652 [0.626, 0.676] | 0.508 [0.485, 0.533] |
| six-head CNN, SGD, OSNMF-PGA | 0.580 [0.566, 0.595] | 0.402 [0.379, 0.424] | 0.781 [0.764, 0.801] | 0.674 [0.652, 0.696] | 0.503 [0.482, 0.524] |
| six-head CNN, SGD, UPGrad | 0.571 [0.555, 0.588] | 0.384 [0.361, 0.407] | 0.781 [0.759, 0.801] | 0.664 [0.639, 0.691] | 0.486 [0.463, 0.510] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 160 | 236 | 97 | 255 |
| six-head CNN, SGD, MGDA | 229 | 167 | 126 | 226 |
| six-head CNN, SGD, MGDA-GN | 156 | 240 | 73 | 279 |
| six-head CNN, SGD, MGDA-LN | 150 | 246 | 72 | 280 |
| six-head CNN, SGD, MGDA-LGN | 155 | 241 | 82 | 270 |
| six-head CNN, SGD, SVD-PGA | 165 | 231 | 88 | 264 |
| six-head CNN, SGD, OSNMF-PGA | 159 | 237 | 77 | 275 |
| six-head CNN, SGD, UPGrad | 152 | 244 | 77 | 275 |
