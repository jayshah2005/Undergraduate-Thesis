# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.572 [0.556, 0.588] |
| six-head small ResNet, SGD, MGDA | 0.771 [0.751, 0.791] |
| six-head small ResNet, SGD, MGDA-GN | 0.807 [0.789, 0.825] |
| six-head small ResNet, SGD, MGDA-LN | 0.794 [0.776, 0.813] |
| six-head small ResNet, SGD, MGDA-LGN | 0.830 [0.812, 0.847] |
| six-head small ResNet, SGD, SVD-PGA | 0.799 [0.783, 0.815] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.803 [0.785, 0.820] |
| six-head small ResNet, SGD, UPGrad | 0.799 [0.778, 0.819] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.887 | 0.859 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.240 | 0.984 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.972 | 0.429 |
| six-head small ResNet, SGD, LS | Vidal | 0.192 | 0.421 |
| six-head small ResNet, SGD, MGDA | Baco | 0.823 | 0.861 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.648 | 0.827 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.904 | 0.831 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.708 | 0.604 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.819 | 0.906 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.740 | 0.826 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.956 | 0.879 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.712 | 0.640 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.883 | 0.839 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.716 | 0.782 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.880 | 0.818 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.696 | 0.728 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.931 | 0.788 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.784 | 0.891 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.896 | 0.961 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.708 | 0.702 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.851 | 0.913 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.968 | 0.747 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.824 | 0.817 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.552 | 0.723 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.907 | 0.840 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.800 | 0.752 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.884 | 0.957 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.620 | 0.665 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.927 | 0.858 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.748 | 0.792 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.888 | 0.925 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.632 | 0.622 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 220 | 0 | 0 | 28 |
| six-head small ResNet, SGD, LS | Cab Franc | 2 | 60 | 154 | 34 |
| six-head small ResNet, SGD, LS | Chardonnay | 2 | 1 | 243 | 4 |
| six-head small ResNet, SGD, LS | Vidal | 32 | 0 | 170 | 48 |
| six-head small ResNet, SGD, MGDA | Baco | 204 | 0 | 2 | 42 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 162 | 33 | 55 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 1 | 4 | 226 | 19 |
| six-head small ResNet, SGD, MGDA | Vidal | 32 | 30 | 11 | 177 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 203 | 0 | 0 | 45 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 1 | 185 | 14 | 50 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 2 | 4 | 239 | 5 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 18 | 35 | 19 | 178 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 219 | 0 | 3 | 26 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 5 | 179 | 36 | 30 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 21 | 220 | 9 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 37 | 29 | 10 | 174 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 231 | 0 | 0 | 17 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 4 | 196 | 7 | 43 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 3 | 8 | 224 | 15 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 55 | 16 | 2 | 177 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 211 | 0 | 13 | 24 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 2 | 242 | 1 | 5 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 20 | 206 | 24 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 18 | 62 | 32 | 138 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 225 | 0 | 3 | 20 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 4 | 200 | 3 | 43 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 6 | 8 | 221 | 15 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 33 | 58 | 4 | 155 |
| six-head small ResNet, SGD, UPGrad | Baco | 230 | 0 | 1 | 17 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 187 | 5 | 58 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 7 | 0 | 222 | 21 |
| six-head small ResNet, SGD, UPGrad | Vidal | 31 | 49 | 12 | 158 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.564 [0.555, 0.575] | 0.525 [0.514, 0.537] | 0.584 [0.572, 0.598] | 0.395 [0.386, 0.405] | 0.451 [0.441, 0.461] |
| six-head small ResNet, SGD, MGDA | 0.527 [0.507, 0.548] | 0.675 [0.643, 0.710] | 0.450 [0.426, 0.477] | 0.388 [0.372, 0.405] | 0.493 [0.472, 0.515] |
| six-head small ResNet, SGD, MGDA-GN | 0.635 [0.615, 0.654] | 0.588 [0.557, 0.620] | 0.659 [0.635, 0.682] | 0.472 [0.449, 0.494] | 0.524 [0.499, 0.548] |
| six-head small ResNet, SGD, MGDA-LN | 0.557 [0.544, 0.571] | 0.690 [0.671, 0.706] | 0.489 [0.471, 0.507] | 0.411 [0.401, 0.422] | 0.515 [0.504, 0.527] |
| six-head small ResNet, SGD, MGDA-LGN | 0.544 [0.525, 0.563] | 0.525 [0.494, 0.553] | 0.554 [0.529, 0.578] | 0.379 [0.361, 0.397] | 0.440 [0.419, 0.461] |
| six-head small ResNet, SGD, SVD-PGA | 0.611 [0.591, 0.632] | 0.667 [0.631, 0.702] | 0.582 [0.558, 0.609] | 0.452 [0.433, 0.472] | 0.539 [0.515, 0.562] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.611 [0.592, 0.630] | 0.608 [0.569, 0.643] | 0.613 [0.590, 0.635] | 0.448 [0.427, 0.468] | 0.516 [0.490, 0.541] |
| six-head small ResNet, SGD, UPGrad | 0.571 [0.555, 0.588] | 0.627 [0.600, 0.655] | 0.542 [0.521, 0.564] | 0.415 [0.399, 0.431] | 0.499 [0.480, 0.518] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 134 | 121 | 205 | 288 |
| six-head small ResNet, SGD, MGDA | 172 | 83 | 271 | 222 |
| six-head small ResNet, SGD, MGDA-GN | 150 | 105 | 168 | 325 |
| six-head small ResNet, SGD, MGDA-LN | 176 | 79 | 252 | 241 |
| six-head small ResNet, SGD, MGDA-LGN | 134 | 121 | 220 | 273 |
| six-head small ResNet, SGD, SVD-PGA | 170 | 85 | 206 | 287 |
| six-head small ResNet, SGD, OSNMF-PGA | 155 | 100 | 191 | 302 |
| six-head small ResNet, SGD, UPGrad | 160 | 95 | 226 | 267 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.584 [0.572, 0.597] | 0.523 [0.508, 0.535] | 0.605 [0.589, 0.621] | 0.314 [0.304, 0.325] | 0.392 [0.382, 0.403] |
| six-head small ResNet, SGD, MGDA | 0.608 [0.590, 0.627] | 0.672 [0.637, 0.707] | 0.586 [0.565, 0.607] | 0.359 [0.343, 0.376] | 0.468 [0.448, 0.490] |
| six-head small ResNet, SGD, MGDA-GN | 0.649 [0.631, 0.666] | 0.586 [0.551, 0.617] | 0.671 [0.651, 0.691] | 0.381 [0.360, 0.400] | 0.462 [0.438, 0.484] |
| six-head small ResNet, SGD, MGDA-LN | 0.581 [0.565, 0.597] | 0.688 [0.668, 0.707] | 0.544 [0.523, 0.566] | 0.342 [0.331, 0.354] | 0.457 [0.444, 0.470] |
| six-head small ResNet, SGD, MGDA-LGN | 0.580 [0.561, 0.598] | 0.523 [0.492, 0.555] | 0.600 [0.577, 0.623] | 0.311 [0.293, 0.328] | 0.390 [0.369, 0.410] |
| six-head small ResNet, SGD, SVD-PGA | 0.684 [0.666, 0.701] | 0.664 [0.629, 0.699] | 0.691 [0.673, 0.712] | 0.426 [0.406, 0.447] | 0.519 [0.495, 0.544] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.706 [0.692, 0.721] | 0.605 [0.566, 0.645] | 0.741 [0.726, 0.756] | 0.447 [0.426, 0.468] | 0.514 [0.489, 0.540] |
| six-head small ResNet, SGD, UPGrad | 0.593 [0.575, 0.610] | 0.625 [0.594, 0.652] | 0.582 [0.562, 0.602] | 0.340 [0.325, 0.356] | 0.441 [0.422, 0.459] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 134 | 122 | 293 | 449 |
| six-head small ResNet, SGD, MGDA | 172 | 84 | 307 | 435 |
| six-head small ResNet, SGD, MGDA-GN | 150 | 106 | 244 | 498 |
| six-head small ResNet, SGD, MGDA-LN | 176 | 80 | 338 | 404 |
| six-head small ResNet, SGD, MGDA-LGN | 134 | 122 | 297 | 445 |
| six-head small ResNet, SGD, SVD-PGA | 170 | 86 | 229 | 513 |
| six-head small ResNet, SGD, OSNMF-PGA | 155 | 101 | 192 | 550 |
| six-head small ResNet, SGD, UPGrad | 160 | 96 | 310 | 432 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.555 [0.538, 0.573] | 0.485 [0.463, 0.509] | 0.679 [0.654, 0.701] | 0.727 [0.710, 0.744] | 0.582 [0.562, 0.602] |
| six-head small ResNet, SGD, MGDA | 0.632 [0.617, 0.647] | 0.573 [0.553, 0.593] | 0.737 [0.717, 0.756] | 0.793 [0.780, 0.807] | 0.665 [0.648, 0.682] |
| six-head small ResNet, SGD, MGDA-GN | 0.626 [0.610, 0.642] | 0.634 [0.612, 0.656] | 0.612 [0.590, 0.634] | 0.743 [0.730, 0.756] | 0.684 [0.668, 0.700] |
| six-head small ResNet, SGD, MGDA-LN | 0.664 [0.648, 0.681] | 0.609 [0.589, 0.631] | 0.762 [0.740, 0.787] | 0.819 [0.803, 0.835] | 0.698 [0.681, 0.716] |
| six-head small ResNet, SGD, MGDA-LGN | 0.662 [0.649, 0.675] | 0.626 [0.611, 0.642] | 0.726 [0.704, 0.748] | 0.801 [0.788, 0.814] | 0.703 [0.690, 0.716] |
| six-head small ResNet, SGD, SVD-PGA | 0.677 [0.662, 0.691] | 0.725 [0.705, 0.744] | 0.593 [0.568, 0.618] | 0.759 [0.746, 0.770] | 0.742 [0.728, 0.754] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.627 [0.612, 0.642] | 0.620 [0.603, 0.639] | 0.640 [0.612, 0.668] | 0.752 [0.738, 0.768] | 0.680 [0.665, 0.694] |
| six-head small ResNet, SGD, UPGrad | 0.680 [0.665, 0.696] | 0.719 [0.700, 0.739] | 0.612 [0.587, 0.640] | 0.766 [0.753, 0.779] | 0.742 [0.728, 0.756] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 309 | 328 | 116 | 245 |
| six-head small ResNet, SGD, MGDA | 365 | 272 | 95 | 266 |
| six-head small ResNet, SGD, MGDA-GN | 404 | 233 | 140 | 221 |
| six-head small ResNet, SGD, MGDA-LN | 388 | 249 | 86 | 275 |
| six-head small ResNet, SGD, MGDA-LGN | 399 | 238 | 99 | 262 |
| six-head small ResNet, SGD, SVD-PGA | 462 | 175 | 147 | 214 |
| six-head small ResNet, SGD, OSNMF-PGA | 395 | 242 | 130 | 231 |
| six-head small ResNet, SGD, UPGrad | 458 | 179 | 140 | 221 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.505 [0.485, 0.527] | 0.348 [0.321, 0.381] | 0.682 [0.656, 0.705] | 0.552 [0.522, 0.581] | 0.427 [0.398, 0.458] |
| six-head small ResNet, SGD, MGDA | 0.564 [0.548, 0.580] | 0.396 [0.371, 0.419] | 0.753 [0.733, 0.773] | 0.643 [0.619, 0.667] | 0.491 [0.466, 0.512] |
| six-head small ResNet, SGD, MGDA-GN | 0.539 [0.521, 0.559] | 0.462 [0.434, 0.490] | 0.625 [0.602, 0.648] | 0.581 [0.561, 0.603] | 0.515 [0.491, 0.539] |
| six-head small ResNet, SGD, MGDA-LN | 0.580 [0.560, 0.600] | 0.404 [0.376, 0.434] | 0.778 [0.753, 0.801] | 0.672 [0.642, 0.702] | 0.505 [0.477, 0.533] |
| six-head small ResNet, SGD, MGDA-LGN | 0.567 [0.549, 0.583] | 0.412 [0.386, 0.434] | 0.741 [0.719, 0.764] | 0.642 [0.617, 0.665] | 0.502 [0.478, 0.525] |
| six-head small ResNet, SGD, SVD-PGA | 0.587 [0.567, 0.606] | 0.568 [0.538, 0.596] | 0.608 [0.582, 0.634] | 0.620 [0.600, 0.640] | 0.593 [0.570, 0.614] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.524 [0.505, 0.544] | 0.409 [0.384, 0.434] | 0.653 [0.625, 0.682] | 0.570 [0.546, 0.597] | 0.476 [0.454, 0.501] |
| six-head small ResNet, SGD, UPGrad | 0.594 [0.574, 0.615] | 0.563 [0.535, 0.593] | 0.628 [0.599, 0.653] | 0.630 [0.609, 0.652] | 0.595 [0.572, 0.618] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 138 | 258 | 112 | 240 |
| six-head small ResNet, SGD, MGDA | 157 | 239 | 87 | 265 |
| six-head small ResNet, SGD, MGDA-GN | 183 | 213 | 132 | 220 |
| six-head small ResNet, SGD, MGDA-LN | 160 | 236 | 78 | 274 |
| six-head small ResNet, SGD, MGDA-LGN | 163 | 233 | 91 | 261 |
| six-head small ResNet, SGD, SVD-PGA | 225 | 171 | 138 | 214 |
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 234 | 122 | 230 |
| six-head small ResNet, SGD, UPGrad | 223 | 173 | 131 | 221 |
