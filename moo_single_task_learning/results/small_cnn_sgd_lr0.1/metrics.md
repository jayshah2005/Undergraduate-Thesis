# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.625 [0.605, 0.644] |
| six-head CNN, SGD, MGDA | 0.821 [0.802, 0.838] |
| six-head CNN, SGD, MGDA-GN | 0.801 [0.785, 0.817] |
| six-head CNN, SGD, MGDA-LN | 0.895 [0.881, 0.909] |
| six-head CNN, SGD, MGDA-LGN | 0.831 [0.814, 0.847] |
| six-head CNN, SGD, SVD-PGA | 0.852 [0.835, 0.867] |
| six-head CNN, SGD, OSNMF-PGA | 0.829 [0.812, 0.846] |
| six-head CNN, SGD, UPGrad | 0.874 [0.858, 0.889] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.903 | 0.609 |
| six-head CNN, SGD, LS | Cab Franc | 0.644 | 0.671 |
| six-head CNN, SGD, LS | Chardonnay | 0.712 | 0.764 |
| six-head CNN, SGD, LS | Vidal | 0.244 | 0.389 |
| six-head CNN, SGD, MGDA | Baco | 0.931 | 0.975 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.684 | 0.781 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.980 | 0.857 |
| six-head CNN, SGD, MGDA | Vidal | 0.688 | 0.672 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.907 | 0.723 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.780 | 0.812 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.924 | 0.875 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.592 | 0.809 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.956 | 0.967 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.932 | 0.818 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.948 | 0.960 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.744 | 0.842 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.859 | 0.918 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.720 | 0.853 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.988 | 0.852 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.756 | 0.713 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.931 | 0.947 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.840 | 0.753 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.928 | 0.939 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.708 | 0.776 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.895 | 0.844 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.772 | 0.915 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.896 | 0.855 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.752 | 0.718 |
| six-head CNN, SGD, UPGrad | Baco | 0.940 | 0.928 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.868 | 0.828 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.956 | 0.937 |
| six-head CNN, SGD, UPGrad | Vidal | 0.732 | 0.796 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 224 | 1 | 8 | 15 |
| six-head CNN, SGD, LS | Cab Franc | 34 | 161 | 4 | 51 |
| six-head CNN, SGD, LS | Chardonnay | 32 | 10 | 178 | 30 |
| six-head CNN, SGD, LS | Vidal | 78 | 68 | 43 | 61 |
| six-head CNN, SGD, MGDA | Baco | 231 | 0 | 6 | 11 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 171 | 10 | 69 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 1 | 245 | 4 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 47 | 25 | 172 |
| six-head CNN, SGD, MGDA-GN | Baco | 225 | 0 | 10 | 13 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 32 | 195 | 7 | 16 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 5 | 8 | 231 | 6 |
| six-head CNN, SGD, MGDA-GN | Vidal | 49 | 37 | 16 | 148 |
| six-head CNN, SGD, MGDA-LN | Baco | 237 | 0 | 1 | 10 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 233 | 2 | 15 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 3 | 237 | 10 |
| six-head CNN, SGD, MGDA-LN | Vidal | 8 | 49 | 7 | 186 |
| six-head CNN, SGD, MGDA-LGN | Baco | 213 | 0 | 14 | 21 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 4 | 180 | 14 | 52 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 15 | 31 | 15 | 189 |
| six-head CNN, SGD, SVD-PGA | Baco | 231 | 0 | 1 | 16 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 1 | 210 | 9 | 30 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 1 | 12 | 232 | 5 |
| six-head CNN, SGD, SVD-PGA | Vidal | 11 | 57 | 5 | 177 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 222 | 0 | 18 | 8 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 193 | 16 | 41 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 224 | 25 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 41 | 17 | 4 | 188 |
| six-head CNN, SGD, UPGrad | Baco | 233 | 0 | 7 | 8 |
| six-head CNN, SGD, UPGrad | Cab Franc | 1 | 217 | 2 | 30 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 2 | 239 | 9 |
| six-head CNN, SGD, UPGrad | Vidal | 17 | 43 | 7 | 183 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.552 [0.540, 0.564] | 0.545 [0.529, 0.561] | 0.556 [0.538, 0.574] | 0.388 [0.377, 0.400] | 0.454 [0.442, 0.466] |
| six-head CNN, SGD, MGDA | 0.663 [0.647, 0.680] | 0.573 [0.533, 0.612] | 0.710 [0.694, 0.726] | 0.505 [0.484, 0.527] | 0.537 [0.509, 0.564] |
| six-head CNN, SGD, MGDA-GN | 0.598 [0.587, 0.610] | 0.655 [0.635, 0.671] | 0.568 [0.554, 0.584] | 0.439 [0.429, 0.451] | 0.526 [0.514, 0.538] |
| six-head CNN, SGD, MGDA-LN | 0.638 [0.623, 0.652] | 0.729 [0.702, 0.753] | 0.590 [0.570, 0.606] | 0.479 [0.465, 0.494] | 0.579 [0.561, 0.595] |
| six-head CNN, SGD, MGDA-LGN | 0.622 [0.608, 0.635] | 0.502 [0.482, 0.522] | 0.684 [0.665, 0.700] | 0.451 [0.434, 0.467] | 0.475 [0.458, 0.491] |
| six-head CNN, SGD, SVD-PGA | 0.638 [0.624, 0.651] | 0.588 [0.565, 0.608] | 0.663 [0.647, 0.680] | 0.475 [0.458, 0.490] | 0.525 [0.508, 0.541] |
| six-head CNN, SGD, OSNMF-PGA | 0.619 [0.603, 0.636] | 0.612 [0.584, 0.639] | 0.623 [0.602, 0.645] | 0.456 [0.440, 0.475] | 0.523 [0.505, 0.543] |
| six-head CNN, SGD, UPGrad | 0.644 [0.632, 0.656] | 0.741 [0.718, 0.765] | 0.594 [0.580, 0.609] | 0.486 [0.474, 0.497] | 0.587 [0.572, 0.601] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 139 | 116 | 219 | 274 |
| six-head CNN, SGD, MGDA | 146 | 109 | 143 | 350 |
| six-head CNN, SGD, MGDA-GN | 167 | 88 | 213 | 280 |
| six-head CNN, SGD, MGDA-LN | 186 | 69 | 202 | 291 |
| six-head CNN, SGD, MGDA-LGN | 128 | 127 | 156 | 337 |
| six-head CNN, SGD, SVD-PGA | 150 | 105 | 166 | 327 |
| six-head CNN, SGD, OSNMF-PGA | 156 | 99 | 186 | 307 |
| six-head CNN, SGD, UPGrad | 189 | 66 | 200 | 293 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.555 [0.542, 0.568] | 0.543 [0.527, 0.559] | 0.559 [0.543, 0.575] | 0.298 [0.288, 0.308] | 0.385 [0.373, 0.397] |
| six-head CNN, SGD, MGDA | 0.737 [0.723, 0.752] | 0.570 [0.531, 0.609] | 0.795 [0.782, 0.809] | 0.490 [0.466, 0.514] | 0.527 [0.499, 0.554] |
| six-head CNN, SGD, MGDA-GN | 0.630 [0.619, 0.642] | 0.652 [0.633, 0.668] | 0.623 [0.608, 0.637] | 0.374 [0.363, 0.385] | 0.475 [0.463, 0.487] |
| six-head CNN, SGD, MGDA-LN | 0.712 [0.698, 0.724] | 0.727 [0.699, 0.754] | 0.708 [0.691, 0.721] | 0.462 [0.445, 0.476] | 0.564 [0.546, 0.582] |
| six-head CNN, SGD, MGDA-LGN | 0.694 [0.681, 0.707] | 0.500 [0.480, 0.520] | 0.761 [0.747, 0.776] | 0.420 [0.401, 0.439] | 0.456 [0.439, 0.474] |
| six-head CNN, SGD, SVD-PGA | 0.706 [0.693, 0.718] | 0.586 [0.562, 0.609] | 0.748 [0.733, 0.763] | 0.445 [0.427, 0.462] | 0.506 [0.488, 0.523] |
| six-head CNN, SGD, OSNMF-PGA | 0.659 [0.644, 0.673] | 0.609 [0.578, 0.637] | 0.677 [0.659, 0.693] | 0.394 [0.377, 0.410] | 0.479 [0.458, 0.496] |
| six-head CNN, SGD, UPGrad | 0.719 [0.707, 0.729] | 0.738 [0.711, 0.762] | 0.713 [0.701, 0.725] | 0.470 [0.456, 0.482] | 0.574 [0.558, 0.589] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 139 | 117 | 327 | 415 |
| six-head CNN, SGD, MGDA | 146 | 110 | 152 | 590 |
| six-head CNN, SGD, MGDA-GN | 167 | 89 | 280 | 462 |
| six-head CNN, SGD, MGDA-LN | 186 | 70 | 217 | 525 |
| six-head CNN, SGD, MGDA-LGN | 128 | 128 | 177 | 565 |
| six-head CNN, SGD, SVD-PGA | 150 | 106 | 187 | 555 |
| six-head CNN, SGD, OSNMF-PGA | 156 | 100 | 240 | 502 |
| six-head CNN, SGD, UPGrad | 189 | 67 | 213 | 529 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.549 [0.535, 0.563] | 0.432 [0.413, 0.451] | 0.756 [0.731, 0.778] | 0.758 [0.738, 0.777] | 0.550 [0.533, 0.568] |
| six-head CNN, SGD, MGDA | 0.690 [0.678, 0.703] | 0.677 [0.659, 0.692] | 0.715 [0.695, 0.737] | 0.807 [0.795, 0.820] | 0.736 [0.724, 0.747] |
| six-head CNN, SGD, MGDA-GN | 0.590 [0.576, 0.604] | 0.491 [0.473, 0.510] | 0.765 [0.742, 0.784] | 0.786 [0.771, 0.802] | 0.605 [0.588, 0.621] |
| six-head CNN, SGD, MGDA-LN | 0.650 [0.633, 0.667] | 0.587 [0.564, 0.611] | 0.762 [0.737, 0.787] | 0.813 [0.797, 0.830] | 0.682 [0.664, 0.700] |
| six-head CNN, SGD, MGDA-LGN | 0.645 [0.628, 0.662] | 0.634 [0.611, 0.656] | 0.665 [0.643, 0.687] | 0.770 [0.756, 0.784] | 0.695 [0.678, 0.712] |
| six-head CNN, SGD, SVD-PGA | 0.636 [0.621, 0.651] | 0.573 [0.556, 0.590] | 0.748 [0.717, 0.776] | 0.800 [0.780, 0.819] | 0.668 [0.653, 0.682] |
| six-head CNN, SGD, OSNMF-PGA | 0.626 [0.612, 0.640] | 0.576 [0.560, 0.592] | 0.715 [0.690, 0.742] | 0.781 [0.765, 0.798] | 0.663 [0.649, 0.677] |
| six-head CNN, SGD, UPGrad | 0.642 [0.627, 0.656] | 0.568 [0.548, 0.589] | 0.773 [0.751, 0.795] | 0.815 [0.800, 0.831] | 0.670 [0.653, 0.686] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 275 | 362 | 88 | 273 |
| six-head CNN, SGD, MGDA | 431 | 206 | 103 | 258 |
| six-head CNN, SGD, MGDA-GN | 313 | 324 | 85 | 276 |
| six-head CNN, SGD, MGDA-LN | 374 | 263 | 86 | 275 |
| six-head CNN, SGD, MGDA-LGN | 404 | 233 | 121 | 240 |
| six-head CNN, SGD, SVD-PGA | 365 | 272 | 91 | 270 |
| six-head CNN, SGD, OSNMF-PGA | 367 | 270 | 103 | 258 |
| six-head CNN, SGD, UPGrad | 362 | 275 | 82 | 279 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.499 [0.484, 0.513] | 0.268 [0.250, 0.288] | 0.759 [0.736, 0.781] | 0.555 [0.525, 0.584] | 0.361 [0.340, 0.383] |
| six-head CNN, SGD, MGDA | 0.606 [0.590, 0.622] | 0.492 [0.470, 0.515] | 0.733 [0.710, 0.756] | 0.675 [0.655, 0.696] | 0.569 [0.549, 0.590] |
| six-head CNN, SGD, MGDA-GN | 0.512 [0.497, 0.527] | 0.278 [0.258, 0.298] | 0.776 [0.756, 0.795] | 0.582 [0.554, 0.612] | 0.376 [0.354, 0.399] |
| six-head CNN, SGD, MGDA-LN | 0.564 [0.543, 0.584] | 0.374 [0.338, 0.407] | 0.778 [0.750, 0.804] | 0.655 [0.621, 0.687] | 0.476 [0.441, 0.507] |
| six-head CNN, SGD, MGDA-LGN | 0.579 [0.560, 0.598] | 0.495 [0.467, 0.523] | 0.673 [0.651, 0.696] | 0.630 [0.610, 0.651] | 0.554 [0.531, 0.577] |
| six-head CNN, SGD, SVD-PGA | 0.535 [0.515, 0.553] | 0.331 [0.306, 0.356] | 0.764 [0.733, 0.793] | 0.612 [0.577, 0.646] | 0.430 [0.401, 0.454] |
| six-head CNN, SGD, OSNMF-PGA | 0.516 [0.497, 0.533] | 0.323 [0.298, 0.348] | 0.733 [0.707, 0.759] | 0.577 [0.544, 0.607] | 0.414 [0.388, 0.440] |
| six-head CNN, SGD, UPGrad | 0.551 [0.532, 0.568] | 0.341 [0.313, 0.369] | 0.787 [0.764, 0.810] | 0.643 [0.612, 0.671] | 0.446 [0.417, 0.473] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 106 | 290 | 85 | 267 |
| six-head CNN, SGD, MGDA | 195 | 201 | 94 | 258 |
| six-head CNN, SGD, MGDA-GN | 110 | 286 | 79 | 273 |
| six-head CNN, SGD, MGDA-LN | 148 | 248 | 78 | 274 |
| six-head CNN, SGD, MGDA-LGN | 196 | 200 | 115 | 237 |
| six-head CNN, SGD, SVD-PGA | 131 | 265 | 83 | 269 |
| six-head CNN, SGD, OSNMF-PGA | 128 | 268 | 94 | 258 |
| six-head CNN, SGD, UPGrad | 135 | 261 | 75 | 277 |
