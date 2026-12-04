# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.892 [0.879, 0.905] |
| six-head small ResNet, AdamW, MGDA | 0.904 [0.892, 0.916] |
| six-head small ResNet, AdamW, MGDA-GN | 0.832 [0.817, 0.847] |
| six-head small ResNet, AdamW, MGDA-LN | 0.853 [0.837, 0.868] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.870 [0.855, 0.886] |
| six-head small ResNet, AdamW, SVD-PGA | 0.840 [0.823, 0.856] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.826 [0.811, 0.840] |
| six-head small ResNet, AdamW, UPGrad | 0.896 [0.888, 0.904] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.944 | 0.992 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.840 | 0.830 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.964 | 0.945 |
| six-head small ResNet, AdamW, LS | Vidal | 0.820 | 0.807 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.976 | 0.980 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.888 | 0.804 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.988 | 0.954 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.764 | 0.884 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.831 | 1.000 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.760 | 0.792 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.936 | 0.951 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.800 | 0.654 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.883 | 0.969 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.752 | 0.810 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.988 | 0.898 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.788 | 0.743 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.782 | 0.995 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.816 | 0.899 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.988 | 0.852 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.892 | 0.780 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.903 | 0.914 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.736 | 0.811 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.976 | 0.897 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.744 | 0.732 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.980 | 0.976 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.848 | 0.774 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.864 | 0.812 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.612 | 0.732 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.992 | 0.796 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.820 | 0.928 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.988 | 0.939 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.784 | 0.956 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 234 | 0 | 12 | 2 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 210 | 2 | 38 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 0 | 241 | 9 |
| six-head small ResNet, AdamW, LS | Vidal | 2 | 43 | 0 | 205 |
| six-head small ResNet, AdamW, MGDA | Baco | 242 | 0 | 6 | 0 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 222 | 6 | 22 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, AdamW, MGDA | Vidal | 5 | 54 | 0 | 191 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 206 | 0 | 0 | 42 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0 | 190 | 12 | 48 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 234 | 16 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0 | 50 | 0 | 200 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 219 | 2 | 14 | 13 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0 | 188 | 9 | 53 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 1 | 0 | 247 | 2 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 6 | 42 | 5 | 197 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 194 | 0 | 36 | 18 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 204 | 4 | 42 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 1 | 23 | 3 | 223 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 224 | 0 | 6 | 18 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 4 | 184 | 15 | 47 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 3 | 0 | 244 | 3 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 14 | 43 | 7 | 186 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 243 | 0 | 2 | 3 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0 | 212 | 0 | 38 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 5 | 14 | 216 | 15 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 1 | 48 | 48 | 153 |
| six-head small ResNet, AdamW, UPGrad | Baco | 246 | 0 | 0 | 2 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 25 | 205 | 15 | 5 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 1 | 0 | 247 | 2 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 37 | 16 | 1 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.527 [0.511, 0.543] | 0.725 [0.702, 0.749] | 0.424 [0.404, 0.444] | 0.394 [0.383, 0.406] | 0.511 [0.497, 0.525] |
| six-head small ResNet, AdamW, MGDA | 0.604 [0.583, 0.626] | 0.604 [0.569, 0.635] | 0.604 [0.578, 0.633] | 0.441 [0.419, 0.462] | 0.510 [0.485, 0.532] |
| six-head small ResNet, AdamW, MGDA-GN | 0.559 [0.541, 0.576] | 0.663 [0.627, 0.698] | 0.505 [0.487, 0.525] | 0.409 [0.394, 0.425] | 0.506 [0.484, 0.527] |
| six-head small ResNet, AdamW, MGDA-LN | 0.588 [0.574, 0.602] | 0.831 [0.804, 0.859] | 0.462 [0.448, 0.477] | 0.444 [0.433, 0.455] | 0.579 [0.564, 0.594] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.544 [0.531, 0.557] | 0.710 [0.686, 0.733] | 0.458 [0.444, 0.473] | 0.404 [0.393, 0.415] | 0.515 [0.500, 0.529] |
| six-head small ResNet, AdamW, SVD-PGA | 0.620 [0.606, 0.635] | 0.749 [0.725, 0.773] | 0.554 [0.533, 0.572] | 0.465 [0.452, 0.478] | 0.574 [0.557, 0.589] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.576 [0.560, 0.594] | 0.753 [0.722, 0.784] | 0.485 [0.466, 0.505] | 0.430 [0.417, 0.445] | 0.548 [0.530, 0.567] |
| six-head small ResNet, AdamW, UPGrad | 0.579 [0.563, 0.595] | 0.667 [0.643, 0.694] | 0.533 [0.513, 0.554] | 0.425 [0.411, 0.440] | 0.519 [0.502, 0.537] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 185 | 70 | 284 | 209 |
| six-head small ResNet, AdamW, MGDA | 154 | 101 | 195 | 298 |
| six-head small ResNet, AdamW, MGDA-GN | 169 | 86 | 244 | 249 |
| six-head small ResNet, AdamW, MGDA-LN | 212 | 43 | 265 | 228 |
| six-head small ResNet, AdamW, MGDA-LGN | 181 | 74 | 267 | 226 |
| six-head small ResNet, AdamW, SVD-PGA | 191 | 64 | 220 | 273 |
| six-head small ResNet, AdamW, OSNMF-PGA | 192 | 63 | 254 | 239 |
| six-head small ResNet, AdamW, UPGrad | 170 | 85 | 230 | 263 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.604 [0.588, 0.620] | 0.723 [0.699, 0.746] | 0.563 [0.542, 0.584] | 0.363 [0.351, 0.376] | 0.484 [0.470, 0.499] |
| six-head small ResNet, AdamW, MGDA | 0.639 [0.622, 0.655] | 0.602 [0.566, 0.633] | 0.652 [0.633, 0.671] | 0.374 [0.355, 0.392] | 0.461 [0.438, 0.483] |
| six-head small ResNet, AdamW, MGDA-GN | 0.611 [0.597, 0.624] | 0.660 [0.625, 0.691] | 0.594 [0.580, 0.609] | 0.360 [0.345, 0.374] | 0.466 [0.446, 0.485] |
| six-head small ResNet, AdamW, MGDA-LN | 0.658 [0.645, 0.670] | 0.828 [0.801, 0.855] | 0.600 [0.585, 0.615] | 0.417 [0.404, 0.428] | 0.554 [0.539, 0.569] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.610 [0.598, 0.621] | 0.707 [0.680, 0.730] | 0.577 [0.565, 0.589] | 0.366 [0.355, 0.377] | 0.482 [0.467, 0.496] |
| six-head small ResNet, AdamW, SVD-PGA | 0.693 [0.678, 0.707] | 0.746 [0.719, 0.770] | 0.675 [0.658, 0.693] | 0.442 [0.426, 0.458] | 0.555 [0.538, 0.571] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.634 [0.617, 0.651] | 0.750 [0.719, 0.781] | 0.594 [0.574, 0.615] | 0.389 [0.374, 0.406] | 0.513 [0.493, 0.532] |
| six-head small ResNet, AdamW, UPGrad | 0.602 [0.586, 0.618] | 0.664 [0.637, 0.688] | 0.581 [0.562, 0.600] | 0.353 [0.340, 0.367] | 0.461 [0.444, 0.478] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 185 | 71 | 324 | 418 |
| six-head small ResNet, AdamW, MGDA | 154 | 102 | 258 | 484 |
| six-head small ResNet, AdamW, MGDA-GN | 169 | 87 | 301 | 441 |
| six-head small ResNet, AdamW, MGDA-LN | 212 | 44 | 297 | 445 |
| six-head small ResNet, AdamW, MGDA-LGN | 181 | 75 | 314 | 428 |
| six-head small ResNet, AdamW, SVD-PGA | 191 | 65 | 241 | 501 |
| six-head small ResNet, AdamW, OSNMF-PGA | 192 | 64 | 301 | 441 |
| six-head small ResNet, AdamW, UPGrad | 170 | 86 | 311 | 431 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.643 [0.628, 0.657] | 0.535 [0.516, 0.554] | 0.834 [0.812, 0.856] | 0.850 [0.832, 0.868] | 0.657 [0.640, 0.673] |
| six-head small ResNet, AdamW, MGDA | 0.681 [0.666, 0.695] | 0.694 [0.675, 0.713] | 0.659 [0.637, 0.681] | 0.782 [0.769, 0.795] | 0.735 [0.721, 0.749] |
| six-head small ResNet, AdamW, MGDA-GN | 0.665 [0.649, 0.681] | 0.604 [0.584, 0.625] | 0.773 [0.745, 0.801] | 0.824 [0.806, 0.843] | 0.697 [0.681, 0.714] |
| six-head small ResNet, AdamW, MGDA-LN | 0.672 [0.658, 0.686] | 0.662 [0.645, 0.681] | 0.690 [0.668, 0.715] | 0.790 [0.778, 0.803] | 0.721 [0.707, 0.734] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.652 [0.636, 0.667] | 0.587 [0.567, 0.608] | 0.767 [0.742, 0.792] | 0.817 [0.800, 0.833] | 0.683 [0.666, 0.699] |
| six-head small ResNet, AdamW, SVD-PGA | 0.670 [0.654, 0.685] | 0.692 [0.672, 0.711] | 0.632 [0.607, 0.657] | 0.768 [0.756, 0.781] | 0.728 [0.713, 0.742] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.683 [0.666, 0.699] | 0.666 [0.645, 0.684] | 0.715 [0.684, 0.742] | 0.805 [0.787, 0.821] | 0.729 [0.713, 0.743] |
| six-head small ResNet, AdamW, UPGrad | 0.676 [0.659, 0.692] | 0.655 [0.634, 0.675] | 0.715 [0.687, 0.740] | 0.802 [0.786, 0.817] | 0.721 [0.705, 0.736] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 341 | 296 | 60 | 301 |
| six-head small ResNet, AdamW, MGDA | 442 | 195 | 123 | 238 |
| six-head small ResNet, AdamW, MGDA-GN | 385 | 252 | 82 | 279 |
| six-head small ResNet, AdamW, MGDA-LN | 422 | 215 | 112 | 249 |
| six-head small ResNet, AdamW, MGDA-LGN | 374 | 263 | 84 | 277 |
| six-head small ResNet, AdamW, SVD-PGA | 441 | 196 | 133 | 228 |
| six-head small ResNet, AdamW, OSNMF-PGA | 424 | 213 | 103 | 258 |
| six-head small ResNet, AdamW, UPGrad | 417 | 220 | 103 | 258 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.545 [0.525, 0.564] | 0.273 [0.245, 0.303] | 0.852 [0.827, 0.875] | 0.675 [0.632, 0.715] | 0.388 [0.355, 0.422] |
| six-head small ResNet, AdamW, MGDA | 0.592 [0.575, 0.611] | 0.520 [0.492, 0.548] | 0.673 [0.648, 0.699] | 0.642 [0.621, 0.663] | 0.575 [0.552, 0.597] |
| six-head small ResNet, AdamW, MGDA-GN | 0.570 [0.549, 0.590] | 0.371 [0.341, 0.402] | 0.793 [0.764, 0.821] | 0.668 [0.633, 0.701] | 0.477 [0.447, 0.508] |
| six-head small ResNet, AdamW, MGDA-LN | 0.584 [0.567, 0.600] | 0.477 [0.452, 0.503] | 0.705 [0.682, 0.727] | 0.645 [0.623, 0.667] | 0.549 [0.525, 0.570] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.563 [0.544, 0.582] | 0.364 [0.336, 0.394] | 0.787 [0.761, 0.812] | 0.658 [0.626, 0.689] | 0.468 [0.439, 0.497] |
| six-head small ResNet, AdamW, SVD-PGA | 0.578 [0.557, 0.598] | 0.515 [0.485, 0.545] | 0.648 [0.622, 0.673] | 0.622 [0.600, 0.644] | 0.564 [0.539, 0.589] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.598 [0.575, 0.619] | 0.480 [0.449, 0.513] | 0.730 [0.699, 0.759] | 0.667 [0.638, 0.695] | 0.558 [0.531, 0.585] |
| six-head small ResNet, AdamW, UPGrad | 0.587 [0.568, 0.607] | 0.457 [0.429, 0.487] | 0.733 [0.707, 0.759] | 0.658 [0.632, 0.685] | 0.539 [0.514, 0.566] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 108 | 288 | 52 | 300 |
| six-head small ResNet, AdamW, MGDA | 206 | 190 | 115 | 237 |
| six-head small ResNet, AdamW, MGDA-GN | 147 | 249 | 73 | 279 |
| six-head small ResNet, AdamW, MGDA-LN | 189 | 207 | 104 | 248 |
| six-head small ResNet, AdamW, MGDA-LGN | 144 | 252 | 75 | 277 |
| six-head small ResNet, AdamW, SVD-PGA | 204 | 192 | 124 | 228 |
| six-head small ResNet, AdamW, OSNMF-PGA | 190 | 206 | 95 | 257 |
| six-head small ResNet, AdamW, UPGrad | 181 | 215 | 94 | 258 |
