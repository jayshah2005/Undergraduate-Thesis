# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.890 [0.875, 0.905] |
| six-head small ResNet, SGD, MGDA | 0.805 [0.785, 0.824] |
| six-head small ResNet, SGD, MGDA-GN | 0.837 [0.822, 0.852] |
| six-head small ResNet, SGD, MGDA-LN | 0.859 [0.841, 0.876] |
| six-head small ResNet, SGD, MGDA-LGN | 0.851 [0.835, 0.867] |
| six-head small ResNet, SGD, SVD-PGA | 0.795 [0.782, 0.809] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.845 [0.830, 0.860] |
| six-head small ResNet, SGD, UPGrad | 0.914 [0.901, 0.928] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.972 | 1.000 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.844 | 0.847 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.920 | 0.966 |
| six-head small ResNet, SGD, LS | Vidal | 0.824 | 0.763 |
| six-head small ResNet, SGD, MGDA | Baco | 0.887 | 0.866 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.636 | 0.898 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.948 | 0.837 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.748 | 0.658 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.960 | 1.000 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.864 | 0.711 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.912 | 0.919 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.612 | 0.736 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.903 | 0.953 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.764 | 0.884 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.972 | 0.903 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.796 | 0.716 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.915 | 0.897 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.784 | 0.907 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.916 | 0.920 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.788 | 0.704 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.847 | 1.000 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.968 | 0.639 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.760 | 0.896 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.604 | 0.766 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.931 | 0.996 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.844 | 0.733 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.964 | 0.920 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.640 | 0.741 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.948 | 0.959 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.940 | 0.874 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.980 | 0.946 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.788 | 0.876 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 241 | 0 | 1 | 6 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 211 | 1 | 38 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 0 | 230 | 20 |
| six-head small ResNet, SGD, LS | Vidal | 0 | 38 | 6 | 206 |
| six-head small ResNet, SGD, MGDA | Baco | 220 | 0 | 0 | 28 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 3 | 159 | 32 | 56 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 0 | 237 | 13 |
| six-head small ResNet, SGD, MGDA | Vidal | 31 | 18 | 14 | 187 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 238 | 0 | 0 | 10 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 216 | 11 | 23 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 0 | 228 | 22 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0 | 88 | 9 | 153 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 224 | 0 | 8 | 16 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 191 | 3 | 56 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 11 | 25 | 15 | 199 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 227 | 0 | 9 | 12 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 196 | 4 | 50 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 229 | 21 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 26 | 20 | 7 | 197 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 210 | 1 | 11 | 26 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 242 | 4 | 4 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 44 | 190 | 16 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0 | 92 | 7 | 151 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 231 | 0 | 0 | 17 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 211 | 7 | 32 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 1 | 1 | 241 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 76 | 14 | 160 |
| six-head small ResNet, SGD, UPGrad | Baco | 235 | 0 | 0 | 13 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 235 | 1 | 14 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 4 | 245 | 1 |
| six-head small ResNet, SGD, UPGrad | Vidal | 10 | 30 | 13 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.618 [0.602, 0.634] | 0.651 [0.631, 0.671] | 0.600 [0.578, 0.621] | 0.457 [0.441, 0.473] | 0.537 [0.521, 0.552] |
| six-head small ResNet, SGD, MGDA | 0.575 [0.553, 0.596] | 0.616 [0.580, 0.651] | 0.554 [0.527, 0.580] | 0.416 [0.395, 0.437] | 0.497 [0.472, 0.521] |
| six-head small ResNet, SGD, MGDA-GN | 0.604 [0.588, 0.620] | 0.718 [0.686, 0.749] | 0.546 [0.527, 0.566] | 0.450 [0.435, 0.465] | 0.553 [0.533, 0.571] |
| six-head small ResNet, SGD, MGDA-LN | 0.634 [0.623, 0.643] | 0.635 [0.620, 0.647] | 0.633 [0.619, 0.647] | 0.472 [0.462, 0.482] | 0.542 [0.530, 0.552] |
| six-head small ResNet, SGD, MGDA-LGN | 0.624 [0.606, 0.642] | 0.588 [0.549, 0.624] | 0.643 [0.623, 0.663] | 0.460 [0.438, 0.480] | 0.516 [0.489, 0.541] |
| six-head small ResNet, SGD, SVD-PGA | 0.595 [0.579, 0.611] | 0.667 [0.643, 0.690] | 0.558 [0.538, 0.578] | 0.438 [0.423, 0.452] | 0.529 [0.512, 0.545] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.611 [0.591, 0.630] | 0.761 [0.733, 0.788] | 0.533 [0.507, 0.558] | 0.458 [0.441, 0.474] | 0.571 [0.553, 0.590] |
| six-head small ResNet, SGD, UPGrad | 0.575 [0.561, 0.588] | 0.675 [0.655, 0.690] | 0.523 [0.505, 0.542] | 0.423 [0.412, 0.434] | 0.520 [0.507, 0.531] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 166 | 89 | 197 | 296 |
| six-head small ResNet, SGD, MGDA | 157 | 98 | 220 | 273 |
| six-head small ResNet, SGD, MGDA-GN | 183 | 72 | 224 | 269 |
| six-head small ResNet, SGD, MGDA-LN | 162 | 93 | 181 | 312 |
| six-head small ResNet, SGD, MGDA-LGN | 150 | 105 | 176 | 317 |
| six-head small ResNet, SGD, SVD-PGA | 170 | 85 | 218 | 275 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 61 | 230 | 263 |
| six-head small ResNet, SGD, UPGrad | 172 | 83 | 235 | 258 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.665 [0.648, 0.680] | 0.648 [0.629, 0.668] | 0.671 [0.650, 0.691] | 0.405 [0.388, 0.421] | 0.498 [0.482, 0.514] |
| six-head small ResNet, SGD, MGDA | 0.623 [0.605, 0.642] | 0.613 [0.578, 0.648] | 0.627 [0.605, 0.647] | 0.362 [0.343, 0.382] | 0.455 [0.432, 0.479] |
| six-head small ResNet, SGD, MGDA-GN | 0.657 [0.643, 0.671] | 0.719 [0.688, 0.750] | 0.636 [0.620, 0.652] | 0.405 [0.391, 0.420] | 0.518 [0.500, 0.537] |
| six-head small ResNet, SGD, MGDA-LN | 0.716 [0.707, 0.725] | 0.633 [0.617, 0.645] | 0.745 [0.734, 0.756] | 0.462 [0.449, 0.474] | 0.534 [0.521, 0.545] |
| six-head small ResNet, SGD, MGDA-LGN | 0.695 [0.680, 0.710] | 0.586 [0.551, 0.621] | 0.733 [0.717, 0.749] | 0.431 [0.409, 0.452] | 0.497 [0.471, 0.522] |
| six-head small ResNet, SGD, SVD-PGA | 0.668 [0.654, 0.682] | 0.664 [0.641, 0.688] | 0.670 [0.652, 0.687] | 0.410 [0.394, 0.426] | 0.507 [0.490, 0.524] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.654 [0.639, 0.670] | 0.758 [0.727, 0.785] | 0.619 [0.600, 0.637] | 0.407 [0.392, 0.422] | 0.529 [0.511, 0.547] |
| six-head small ResNet, SGD, UPGrad | 0.594 [0.580, 0.608] | 0.672 [0.656, 0.688] | 0.567 [0.549, 0.586] | 0.349 [0.338, 0.360] | 0.459 [0.447, 0.471] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 166 | 90 | 244 | 498 |
| six-head small ResNet, SGD, MGDA | 157 | 99 | 277 | 465 |
| six-head small ResNet, SGD, MGDA-GN | 184 | 72 | 270 | 472 |
| six-head small ResNet, SGD, MGDA-LN | 162 | 94 | 189 | 553 |
| six-head small ResNet, SGD, MGDA-LGN | 150 | 106 | 198 | 544 |
| six-head small ResNet, SGD, SVD-PGA | 170 | 86 | 245 | 497 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 62 | 283 | 459 |
| six-head small ResNet, SGD, UPGrad | 172 | 84 | 321 | 421 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.671 [0.659, 0.684] | 0.600 [0.582, 0.617] | 0.798 [0.781, 0.814] | 0.840 [0.828, 0.852] | 0.700 [0.686, 0.713] |
| six-head small ResNet, SGD, MGDA | 0.645 [0.627, 0.662] | 0.658 [0.636, 0.680] | 0.623 [0.593, 0.654] | 0.755 [0.739, 0.771] | 0.703 [0.687, 0.719] |
| six-head small ResNet, SGD, MGDA-GN | 0.679 [0.665, 0.693] | 0.647 [0.628, 0.664] | 0.737 [0.715, 0.759] | 0.813 [0.799, 0.827] | 0.720 [0.706, 0.734] |
| six-head small ResNet, SGD, MGDA-LN | 0.662 [0.646, 0.677] | 0.600 [0.579, 0.619] | 0.773 [0.748, 0.798] | 0.823 [0.807, 0.839] | 0.694 [0.677, 0.708] |
| six-head small ResNet, SGD, MGDA-LGN | 0.634 [0.617, 0.650] | 0.593 [0.573, 0.614] | 0.706 [0.681, 0.734] | 0.781 [0.765, 0.798] | 0.674 [0.657, 0.691] |
| six-head small ResNet, SGD, SVD-PGA | 0.647 [0.634, 0.660] | 0.590 [0.575, 0.604] | 0.748 [0.726, 0.770] | 0.805 [0.790, 0.820] | 0.681 [0.669, 0.694] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.643 [0.626, 0.659] | 0.595 [0.575, 0.614] | 0.729 [0.701, 0.756] | 0.795 [0.777, 0.813] | 0.680 [0.663, 0.697] |
| six-head small ResNet, SGD, UPGrad | 0.689 [0.680, 0.698] | 0.648 [0.637, 0.658] | 0.762 [0.742, 0.781] | 0.828 [0.816, 0.839] | 0.727 [0.719, 0.736] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 382 | 255 | 73 | 288 |
| six-head small ResNet, SGD, MGDA | 419 | 218 | 136 | 225 |
| six-head small ResNet, SGD, MGDA-GN | 412 | 225 | 95 | 266 |
| six-head small ResNet, SGD, MGDA-LN | 382 | 255 | 82 | 279 |
| six-head small ResNet, SGD, MGDA-LGN | 378 | 259 | 106 | 255 |
| six-head small ResNet, SGD, SVD-PGA | 376 | 261 | 91 | 270 |
| six-head small ResNet, SGD, OSNMF-PGA | 379 | 258 | 98 | 263 |
| six-head small ResNet, SGD, UPGrad | 413 | 224 | 86 | 275 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.580 [0.564, 0.596] | 0.369 [0.343, 0.394] | 0.818 [0.798, 0.835] | 0.695 [0.670, 0.722] | 0.482 [0.455, 0.507] |
| six-head small ResNet, SGD, MGDA | 0.549 [0.527, 0.571] | 0.470 [0.437, 0.503] | 0.639 [0.611, 0.670] | 0.594 [0.568, 0.620] | 0.525 [0.496, 0.552] |
| six-head small ResNet, SGD, MGDA-GN | 0.608 [0.592, 0.624] | 0.482 [0.462, 0.505] | 0.750 [0.727, 0.773] | 0.685 [0.662, 0.707] | 0.566 [0.546, 0.585] |
| six-head small ResNet, SGD, MGDA-LN | 0.574 [0.556, 0.591] | 0.381 [0.354, 0.407] | 0.790 [0.767, 0.812] | 0.671 [0.643, 0.701] | 0.486 [0.460, 0.513] |
| six-head small ResNet, SGD, MGDA-LGN | 0.543 [0.524, 0.561] | 0.389 [0.364, 0.417] | 0.716 [0.688, 0.744] | 0.606 [0.578, 0.634] | 0.474 [0.448, 0.499] |
| six-head small ResNet, SGD, SVD-PGA | 0.548 [0.532, 0.564] | 0.356 [0.336, 0.376] | 0.764 [0.741, 0.790] | 0.629 [0.603, 0.657] | 0.455 [0.433, 0.476] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.545 [0.525, 0.564] | 0.369 [0.341, 0.396] | 0.744 [0.716, 0.773] | 0.619 [0.585, 0.650] | 0.462 [0.434, 0.489] |
| six-head small ResNet, SGD, UPGrad | 0.600 [0.587, 0.614] | 0.439 [0.424, 0.455] | 0.781 [0.761, 0.801] | 0.693 [0.672, 0.714] | 0.538 [0.523, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 146 | 250 | 64 | 288 |
| six-head small ResNet, SGD, MGDA | 186 | 210 | 127 | 225 |
| six-head small ResNet, SGD, MGDA-GN | 191 | 205 | 88 | 264 |
| six-head small ResNet, SGD, MGDA-LN | 151 | 245 | 74 | 278 |
| six-head small ResNet, SGD, MGDA-LGN | 154 | 242 | 100 | 252 |
| six-head small ResNet, SGD, SVD-PGA | 141 | 255 | 83 | 269 |
| six-head small ResNet, SGD, OSNMF-PGA | 146 | 250 | 90 | 262 |
| six-head small ResNet, SGD, UPGrad | 174 | 222 | 77 | 275 |
