# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.893 [0.880, 0.906] |
| six-head CNN, SGD, MGDA | 0.846 [0.828, 0.862] |
| six-head CNN, SGD, MGDA-GN | 0.873 [0.858, 0.887] |
| six-head CNN, SGD, MGDA-LN | 0.843 [0.829, 0.858] |
| six-head CNN, SGD, MGDA-LGN | 0.865 [0.850, 0.880] |
| six-head CNN, SGD, SVD-PGA | 0.857 [0.843, 0.870] |
| six-head CNN, SGD, OSNMF-PGA | 0.872 [0.859, 0.885] |
| six-head CNN, SGD, UPGrad | 0.881 [0.867, 0.894] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.940 | 0.903 |
| six-head CNN, SGD, LS | Cab Franc | 0.852 | 0.899 |
| six-head CNN, SGD, LS | Chardonnay | 0.972 | 0.957 |
| six-head CNN, SGD, LS | Vidal | 0.808 | 0.811 |
| six-head CNN, SGD, MGDA | Baco | 0.956 | 0.922 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.756 | 0.778 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.944 | 0.897 |
| six-head CNN, SGD, MGDA | Vidal | 0.728 | 0.774 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.956 | 0.979 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.880 | 0.764 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.864 | 0.956 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.792 | 0.818 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.879 | 0.781 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.800 | 0.976 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.912 | 0.979 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.780 | 0.694 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.972 | 0.956 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.780 | 0.796 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.964 | 0.909 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.744 | 0.788 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.931 | 1.000 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.912 | 0.699 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.816 | 0.936 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.768 | 0.861 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.875 | 0.935 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.832 | 0.860 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.976 | 0.946 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.804 | 0.756 |
| six-head CNN, SGD, UPGrad | Baco | 0.931 | 0.935 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.832 | 0.849 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.972 | 0.935 |
| six-head CNN, SGD, UPGrad | Vidal | 0.788 | 0.801 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 233 | 0 | 6 | 9 |
| six-head CNN, SGD, LS | Cab Franc | 4 | 213 | 1 | 32 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 243 | 6 |
| six-head CNN, SGD, LS | Vidal | 21 | 23 | 4 | 202 |
| six-head CNN, SGD, MGDA | Baco | 237 | 0 | 10 | 1 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 189 | 11 | 50 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 12 | 236 | 2 |
| six-head CNN, SGD, MGDA | Vidal | 20 | 42 | 6 | 182 |
| six-head CNN, SGD, MGDA-GN | Baco | 237 | 0 | 10 | 1 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 220 | 0 | 30 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 21 | 216 | 13 |
| six-head CNN, SGD, MGDA-GN | Vidal | 5 | 47 | 0 | 198 |
| six-head CNN, SGD, MGDA-LN | Baco | 218 | 0 | 0 | 30 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 10 | 200 | 3 | 37 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 3 | 0 | 228 | 19 |
| six-head CNN, SGD, MGDA-LN | Vidal | 48 | 5 | 2 | 195 |
| six-head CNN, SGD, MGDA-LGN | Baco | 241 | 0 | 6 | 1 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 195 | 15 | 40 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 11 | 50 | 3 | 186 |
| six-head CNN, SGD, SVD-PGA | Baco | 231 | 5 | 7 | 5 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 228 | 1 | 21 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 41 | 204 | 5 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0 | 52 | 6 | 192 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 217 | 0 | 10 | 21 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 208 | 4 | 38 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 15 | 34 | 0 | 201 |
| six-head CNN, SGD, UPGrad | Baco | 231 | 0 | 12 | 5 |
| six-head CNN, SGD, UPGrad | Cab Franc | 2 | 208 | 3 | 37 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, UPGrad | Vidal | 14 | 37 | 2 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.632 [0.622, 0.643] | 0.639 [0.624, 0.655] | 0.629 [0.617, 0.643] | 0.471 [0.460, 0.482] | 0.542 [0.531, 0.553] |
| six-head CNN, SGD, MGDA | 0.545 [0.533, 0.557] | 0.761 [0.737, 0.780] | 0.434 [0.422, 0.448] | 0.410 [0.401, 0.419] | 0.533 [0.520, 0.544] |
| six-head CNN, SGD, MGDA-GN | 0.574 [0.556, 0.590] | 0.773 [0.737, 0.804] | 0.471 [0.452, 0.489] | 0.430 [0.416, 0.443] | 0.553 [0.533, 0.571] |
| six-head CNN, SGD, MGDA-LN | 0.580 [0.570, 0.591] | 0.698 [0.682, 0.710] | 0.519 [0.505, 0.533] | 0.429 [0.420, 0.438] | 0.531 [0.521, 0.541] |
| six-head CNN, SGD, MGDA-LGN | 0.616 [0.600, 0.632] | 0.659 [0.635, 0.682] | 0.594 [0.574, 0.615] | 0.457 [0.441, 0.472] | 0.539 [0.522, 0.556] |
| six-head CNN, SGD, SVD-PGA | 0.594 [0.579, 0.608] | 0.753 [0.725, 0.784] | 0.511 [0.495, 0.527] | 0.443 [0.431, 0.456] | 0.558 [0.541, 0.575] |
| six-head CNN, SGD, OSNMF-PGA | 0.604 [0.590, 0.618] | 0.737 [0.706, 0.769] | 0.535 [0.521, 0.550] | 0.451 [0.438, 0.464] | 0.560 [0.540, 0.578] |
| six-head CNN, SGD, UPGrad | 0.582 [0.571, 0.594] | 0.784 [0.761, 0.812] | 0.477 [0.467, 0.489] | 0.437 [0.427, 0.446] | 0.561 [0.547, 0.575] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 163 | 92 | 183 | 310 |
| six-head CNN, SGD, MGDA | 194 | 61 | 279 | 214 |
| six-head CNN, SGD, MGDA-GN | 197 | 58 | 261 | 232 |
| six-head CNN, SGD, MGDA-LN | 178 | 77 | 237 | 256 |
| six-head CNN, SGD, MGDA-LGN | 168 | 87 | 200 | 293 |
| six-head CNN, SGD, SVD-PGA | 192 | 63 | 241 | 252 |
| six-head CNN, SGD, OSNMF-PGA | 188 | 67 | 229 | 264 |
| six-head CNN, SGD, UPGrad | 200 | 55 | 258 | 235 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.721 [0.713, 0.729] | 0.637 [0.621, 0.652] | 0.751 [0.741, 0.760] | 0.468 [0.457, 0.480] | 0.540 [0.528, 0.551] |
| six-head CNN, SGD, MGDA | 0.608 [0.600, 0.617] | 0.758 [0.734, 0.777] | 0.557 [0.549, 0.566] | 0.371 [0.363, 0.379] | 0.498 [0.486, 0.509] |
| six-head CNN, SGD, MGDA-GN | 0.678 [0.666, 0.691] | 0.770 [0.738, 0.801] | 0.647 [0.635, 0.659] | 0.429 [0.416, 0.443] | 0.551 [0.533, 0.569] |
| six-head CNN, SGD, MGDA-LN | 0.675 [0.664, 0.685] | 0.695 [0.680, 0.707] | 0.668 [0.655, 0.681] | 0.420 [0.409, 0.430] | 0.524 [0.512, 0.534] |
| six-head CNN, SGD, MGDA-LGN | 0.660 [0.645, 0.675] | 0.656 [0.629, 0.680] | 0.662 [0.643, 0.681] | 0.401 [0.385, 0.417] | 0.498 [0.480, 0.515] |
| six-head CNN, SGD, SVD-PGA | 0.693 [0.681, 0.704] | 0.750 [0.723, 0.781] | 0.674 [0.663, 0.685] | 0.442 [0.429, 0.456] | 0.557 [0.539, 0.573] |
| six-head CNN, SGD, OSNMF-PGA | 0.702 [0.692, 0.712] | 0.734 [0.703, 0.766] | 0.691 [0.682, 0.701] | 0.451 [0.438, 0.464] | 0.559 [0.541, 0.577] |
| six-head CNN, SGD, UPGrad | 0.680 [0.670, 0.690] | 0.781 [0.754, 0.809] | 0.646 [0.636, 0.655] | 0.432 [0.421, 0.443] | 0.556 [0.542, 0.570] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 163 | 93 | 185 | 557 |
| six-head CNN, SGD, MGDA | 194 | 62 | 329 | 413 |
| six-head CNN, SGD, MGDA-GN | 197 | 59 | 262 | 480 |
| six-head CNN, SGD, MGDA-LN | 178 | 78 | 246 | 496 |
| six-head CNN, SGD, MGDA-LGN | 168 | 88 | 251 | 491 |
| six-head CNN, SGD, SVD-PGA | 192 | 64 | 242 | 500 |
| six-head CNN, SGD, OSNMF-PGA | 188 | 68 | 229 | 513 |
| six-head CNN, SGD, UPGrad | 200 | 56 | 263 | 479 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.664 [0.652, 0.677] | 0.611 [0.595, 0.628] | 0.759 [0.740, 0.778] | 0.817 [0.805, 0.830] | 0.699 [0.686, 0.712] |
| six-head CNN, SGD, MGDA | 0.662 [0.650, 0.674] | 0.631 [0.615, 0.645] | 0.717 [0.698, 0.737] | 0.798 [0.786, 0.810] | 0.705 [0.693, 0.717] |
| six-head CNN, SGD, MGDA-GN | 0.681 [0.669, 0.694] | 0.637 [0.622, 0.655] | 0.759 [0.737, 0.778] | 0.824 [0.811, 0.836] | 0.719 [0.706, 0.731] |
| six-head CNN, SGD, MGDA-LN | 0.627 [0.613, 0.641] | 0.540 [0.523, 0.557] | 0.781 [0.756, 0.803] | 0.813 [0.797, 0.831] | 0.649 [0.635, 0.664] |
| six-head CNN, SGD, MGDA-LGN | 0.692 [0.684, 0.700] | 0.688 [0.677, 0.699] | 0.701 [0.690, 0.712] | 0.802 [0.796, 0.809] | 0.740 [0.733, 0.748] |
| six-head CNN, SGD, SVD-PGA | 0.672 [0.660, 0.684] | 0.617 [0.603, 0.633] | 0.770 [0.751, 0.792] | 0.826 [0.812, 0.840] | 0.706 [0.694, 0.718] |
| six-head CNN, SGD, OSNMF-PGA | 0.679 [0.667, 0.692] | 0.630 [0.612, 0.645] | 0.767 [0.748, 0.787] | 0.827 [0.815, 0.840] | 0.715 [0.702, 0.728] |
| six-head CNN, SGD, UPGrad | 0.677 [0.663, 0.690] | 0.658 [0.640, 0.675] | 0.712 [0.695, 0.729] | 0.801 [0.790, 0.812] | 0.722 [0.709, 0.735] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 389 | 248 | 87 | 274 |
| six-head CNN, SGD, MGDA | 402 | 235 | 102 | 259 |
| six-head CNN, SGD, MGDA-GN | 406 | 231 | 87 | 274 |
| six-head CNN, SGD, MGDA-LN | 344 | 293 | 79 | 282 |
| six-head CNN, SGD, MGDA-LGN | 438 | 199 | 108 | 253 |
| six-head CNN, SGD, SVD-PGA | 393 | 244 | 83 | 278 |
| six-head CNN, SGD, OSNMF-PGA | 401 | 236 | 84 | 277 |
| six-head CNN, SGD, UPGrad | 419 | 218 | 104 | 257 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.568 [0.552, 0.584] | 0.381 [0.356, 0.407] | 0.778 [0.759, 0.798] | 0.659 [0.634, 0.684] | 0.483 [0.457, 0.507] |
| six-head CNN, SGD, MGDA | 0.566 [0.549, 0.582] | 0.417 [0.391, 0.439] | 0.733 [0.713, 0.753] | 0.637 [0.615, 0.659] | 0.504 [0.481, 0.526] |
| six-head CNN, SGD, MGDA-GN | 0.591 [0.574, 0.607] | 0.424 [0.399, 0.449] | 0.778 [0.756, 0.798] | 0.683 [0.658, 0.707] | 0.523 [0.499, 0.547] |
| six-head CNN, SGD, MGDA-LN | 0.521 [0.504, 0.539] | 0.275 [0.253, 0.301] | 0.798 [0.773, 0.821] | 0.606 [0.570, 0.641] | 0.378 [0.350, 0.408] |
| six-head CNN, SGD, MGDA-LGN | 0.603 [0.594, 0.614] | 0.503 [0.487, 0.518] | 0.716 [0.705, 0.727] | 0.666 [0.654, 0.678] | 0.573 [0.559, 0.585] |
| six-head CNN, SGD, SVD-PGA | 0.576 [0.560, 0.592] | 0.386 [0.364, 0.409] | 0.790 [0.767, 0.812] | 0.674 [0.648, 0.700] | 0.491 [0.468, 0.513] |
| six-head CNN, SGD, OSNMF-PGA | 0.591 [0.574, 0.607] | 0.419 [0.394, 0.442] | 0.784 [0.764, 0.804] | 0.686 [0.661, 0.710] | 0.520 [0.497, 0.543] |
| six-head CNN, SGD, UPGrad | 0.588 [0.572, 0.604] | 0.465 [0.442, 0.487] | 0.727 [0.707, 0.747] | 0.657 [0.637, 0.677] | 0.544 [0.523, 0.566] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 151 | 245 | 78 | 274 |
| six-head CNN, SGD, MGDA | 165 | 231 | 94 | 258 |
| six-head CNN, SGD, MGDA-GN | 168 | 228 | 78 | 274 |
| six-head CNN, SGD, MGDA-LN | 109 | 287 | 71 | 281 |
| six-head CNN, SGD, MGDA-LGN | 199 | 197 | 100 | 252 |
| six-head CNN, SGD, SVD-PGA | 153 | 243 | 74 | 278 |
| six-head CNN, SGD, OSNMF-PGA | 166 | 230 | 76 | 276 |
| six-head CNN, SGD, UPGrad | 184 | 212 | 96 | 256 |
