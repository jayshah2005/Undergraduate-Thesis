# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.891 [0.880, 0.902] |
| six-head small ResNet, AdamW, MGDA | 0.773 [0.753, 0.791] |
| six-head small ResNet, AdamW, MGDA-GN | 0.806 [0.787, 0.826] |
| six-head small ResNet, AdamW, MGDA-LN | 0.841 [0.826, 0.858] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.888 [0.872, 0.904] |
| six-head small ResNet, AdamW, SVD-PGA | 0.712 [0.695, 0.729] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.837 [0.821, 0.853] |
| six-head small ResNet, AdamW, UPGrad | 0.866 [0.852, 0.880] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.984 | 0.844 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.808 | 0.967 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.988 | 0.943 |
| six-head small ResNet, AdamW, LS | Vidal | 0.784 | 0.824 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.827 | 0.911 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.616 | 0.794 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.904 | 0.938 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.744 | 0.550 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.831 | 0.967 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.844 | 0.715 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.956 | 0.766 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.592 | 0.831 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.754 | 1.000 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.860 | 0.799 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.968 | 0.840 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.780 | 0.768 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.903 | 0.978 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.868 | 0.838 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.956 | 0.960 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.824 | 0.789 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.750 | 0.729 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.580 | 0.829 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.868 | 0.751 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.652 | 0.584 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.738 | 0.995 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.800 | 0.837 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.964 | 0.873 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.844 | 0.706 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.802 | 0.917 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.916 | 0.888 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.960 | 0.789 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.784 | 0.895 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 202 | 11 | 37 |
| six-head small ResNet, AdamW, LS | Chardonnay | 1 | 0 | 247 | 2 |
| six-head small ResNet, AdamW, LS | Vidal | 44 | 7 | 3 | 196 |
| six-head small ResNet, AdamW, MGDA | Baco | 205 | 0 | 0 | 43 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 154 | 8 | 88 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 3 | 226 | 21 |
| six-head small ResNet, AdamW, MGDA | Vidal | 20 | 37 | 7 | 186 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 206 | 15 | 23 | 4 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0 | 211 | 18 | 21 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 6 | 239 | 5 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 7 | 63 | 32 | 148 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 187 | 0 | 34 | 27 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0 | 215 | 7 | 28 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0 | 4 | 242 | 4 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0 | 50 | 5 | 195 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 224 | 0 | 8 | 16 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 217 | 1 | 32 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 4 | 239 | 7 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 5 | 38 | 1 | 206 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 186 | 0 | 14 | 48 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 17 | 145 | 41 | 47 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 12 | 0 | 217 | 21 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 40 | 30 | 17 | 163 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 183 | 1 | 31 | 33 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0 | 200 | 3 | 47 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0 | 1 | 241 | 8 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 1 | 37 | 1 | 211 |
| six-head small ResNet, AdamW, UPGrad | Baco | 199 | 0 | 45 | 4 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 1 | 229 | 4 | 16 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 1 | 6 | 240 | 3 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 16 | 23 | 15 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.564 [0.548, 0.580] | 0.565 [0.537, 0.596] | 0.564 [0.546, 0.582] | 0.401 [0.385, 0.418] | 0.469 [0.449, 0.491] |
| six-head small ResNet, AdamW, MGDA | 0.614 [0.592, 0.634] | 0.584 [0.549, 0.616] | 0.629 [0.602, 0.653] | 0.449 [0.426, 0.471] | 0.508 [0.482, 0.531] |
| six-head small ResNet, AdamW, MGDA-GN | 0.639 [0.628, 0.650] | 0.725 [0.698, 0.749] | 0.594 [0.586, 0.602] | 0.481 [0.470, 0.491] | 0.578 [0.562, 0.592] |
| six-head small ResNet, AdamW, MGDA-LN | 0.587 [0.574, 0.600] | 0.702 [0.675, 0.725] | 0.527 [0.511, 0.544] | 0.434 [0.422, 0.447] | 0.537 [0.520, 0.551] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.575 [0.556, 0.592] | 0.651 [0.620, 0.678] | 0.535 [0.513, 0.558] | 0.420 [0.403, 0.436] | 0.511 [0.491, 0.529] |
| six-head small ResNet, AdamW, SVD-PGA | 0.608 [0.590, 0.627] | 0.635 [0.608, 0.663] | 0.594 [0.570, 0.619] | 0.448 [0.429, 0.466] | 0.525 [0.506, 0.544] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.634 [0.619, 0.647] | 0.706 [0.678, 0.733] | 0.596 [0.580, 0.611] | 0.475 [0.461, 0.488] | 0.568 [0.549, 0.585] |
| six-head small ResNet, AdamW, UPGrad | 0.592 [0.579, 0.607] | 0.710 [0.690, 0.733] | 0.531 [0.513, 0.550] | 0.439 [0.428, 0.452] | 0.543 [0.529, 0.558] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 144 | 111 | 215 | 278 |
| six-head small ResNet, AdamW, MGDA | 149 | 106 | 183 | 310 |
| six-head small ResNet, AdamW, MGDA-GN | 185 | 70 | 200 | 293 |
| six-head small ResNet, AdamW, MGDA-LN | 179 | 76 | 233 | 260 |
| six-head small ResNet, AdamW, MGDA-LGN | 166 | 89 | 229 | 264 |
| six-head small ResNet, AdamW, SVD-PGA | 162 | 93 | 200 | 293 |
| six-head small ResNet, AdamW, OSNMF-PGA | 180 | 75 | 199 | 294 |
| six-head small ResNet, AdamW, UPGrad | 181 | 74 | 231 | 262 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.643 [0.628, 0.657] | 0.562 [0.531, 0.594] | 0.671 [0.655, 0.687] | 0.371 [0.354, 0.388] | 0.447 [0.426, 0.468] |
| six-head small ResNet, AdamW, MGDA | 0.698 [0.681, 0.714] | 0.582 [0.551, 0.613] | 0.739 [0.718, 0.757] | 0.434 [0.411, 0.457] | 0.497 [0.473, 0.521] |
| six-head small ResNet, AdamW, MGDA-GN | 0.664 [0.651, 0.677] | 0.727 [0.699, 0.750] | 0.643 [0.628, 0.658] | 0.412 [0.399, 0.426] | 0.526 [0.509, 0.541] |
| six-head small ResNet, AdamW, MGDA-LN | 0.638 [0.627, 0.649] | 0.699 [0.672, 0.723] | 0.617 [0.605, 0.629] | 0.387 [0.374, 0.398] | 0.498 [0.481, 0.512] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.649 [0.632, 0.665] | 0.648 [0.617, 0.676] | 0.650 [0.629, 0.670] | 0.390 [0.371, 0.407] | 0.487 [0.465, 0.506] |
| six-head small ResNet, AdamW, SVD-PGA | 0.694 [0.678, 0.708] | 0.633 [0.605, 0.660] | 0.716 [0.697, 0.733] | 0.434 [0.415, 0.453] | 0.515 [0.494, 0.534] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.676 [0.664, 0.687] | 0.703 [0.676, 0.730] | 0.667 [0.655, 0.679] | 0.422 [0.408, 0.435] | 0.527 [0.510, 0.544] |
| six-head small ResNet, AdamW, UPGrad | 0.629 [0.613, 0.645] | 0.707 [0.684, 0.730] | 0.602 [0.582, 0.621] | 0.380 [0.366, 0.394] | 0.495 [0.479, 0.511] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 144 | 112 | 244 | 498 |
| six-head small ResNet, AdamW, MGDA | 149 | 107 | 194 | 548 |
| six-head small ResNet, AdamW, MGDA-GN | 186 | 70 | 265 | 477 |
| six-head small ResNet, AdamW, MGDA-LN | 179 | 77 | 284 | 458 |
| six-head small ResNet, AdamW, MGDA-LGN | 166 | 90 | 260 | 482 |
| six-head small ResNet, AdamW, SVD-PGA | 162 | 94 | 211 | 531 |
| six-head small ResNet, AdamW, OSNMF-PGA | 180 | 76 | 247 | 495 |
| six-head small ResNet, AdamW, UPGrad | 181 | 75 | 295 | 447 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.661 [0.650, 0.672] | 0.609 [0.595, 0.623] | 0.753 [0.737, 0.770] | 0.813 [0.802, 0.825] | 0.697 [0.685, 0.708] |
| six-head small ResNet, AdamW, MGDA | 0.690 [0.678, 0.702] | 0.747 [0.732, 0.763] | 0.590 [0.568, 0.609] | 0.763 [0.753, 0.773] | 0.755 [0.744, 0.765] |
| six-head small ResNet, AdamW, MGDA-GN | 0.658 [0.645, 0.670] | 0.669 [0.651, 0.684] | 0.640 [0.623, 0.659] | 0.766 [0.756, 0.776] | 0.714 [0.701, 0.726] |
| six-head small ResNet, AdamW, MGDA-LN | 0.641 [0.624, 0.658] | 0.587 [0.564, 0.611] | 0.737 [0.712, 0.762] | 0.797 [0.781, 0.814] | 0.676 [0.657, 0.694] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.648 [0.631, 0.665] | 0.647 [0.626, 0.669] | 0.651 [0.623, 0.679] | 0.766 [0.750, 0.781] | 0.701 [0.685, 0.717] |
| six-head small ResNet, AdamW, SVD-PGA | 0.671 [0.659, 0.683] | 0.617 [0.601, 0.633] | 0.767 [0.748, 0.784] | 0.824 [0.811, 0.836] | 0.706 [0.693, 0.718] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.650 [0.634, 0.666] | 0.551 [0.529, 0.571] | 0.825 [0.803, 0.848] | 0.848 [0.831, 0.866] | 0.668 [0.650, 0.685] |
| six-head small ResNet, AdamW, UPGrad | 0.671 [0.657, 0.685] | 0.634 [0.615, 0.651] | 0.737 [0.715, 0.759] | 0.810 [0.796, 0.824] | 0.711 [0.697, 0.725] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 388 | 249 | 89 | 272 |
| six-head small ResNet, AdamW, MGDA | 476 | 161 | 148 | 213 |
| six-head small ResNet, AdamW, MGDA-GN | 426 | 211 | 130 | 231 |
| six-head small ResNet, AdamW, MGDA-LN | 374 | 263 | 95 | 266 |
| six-head small ResNet, AdamW, MGDA-LGN | 412 | 225 | 126 | 235 |
| six-head small ResNet, AdamW, SVD-PGA | 393 | 244 | 84 | 277 |
| six-head small ResNet, AdamW, OSNMF-PGA | 351 | 286 | 63 | 298 |
| six-head small ResNet, AdamW, UPGrad | 404 | 233 | 95 | 266 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.563 [0.548, 0.578] | 0.376 [0.354, 0.399] | 0.773 [0.756, 0.790] | 0.651 [0.628, 0.673] | 0.477 [0.454, 0.498] |
| six-head small ResNet, AdamW, MGDA | 0.604 [0.588, 0.620] | 0.604 [0.581, 0.626] | 0.605 [0.582, 0.625] | 0.632 [0.616, 0.648] | 0.618 [0.600, 0.635] |
| six-head small ResNet, AdamW, MGDA-GN | 0.579 [0.564, 0.594] | 0.513 [0.492, 0.533] | 0.653 [0.636, 0.673] | 0.625 [0.609, 0.641] | 0.563 [0.546, 0.580] |
| six-head small ResNet, AdamW, MGDA-LN | 0.572 [0.552, 0.592] | 0.412 [0.379, 0.442] | 0.753 [0.727, 0.778] | 0.652 [0.624, 0.679] | 0.505 [0.474, 0.534] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.556 [0.535, 0.576] | 0.467 [0.437, 0.497] | 0.656 [0.628, 0.682] | 0.605 [0.579, 0.629] | 0.527 [0.501, 0.552] |
| six-head small ResNet, AdamW, SVD-PGA | 0.575 [0.559, 0.591] | 0.386 [0.361, 0.409] | 0.787 [0.767, 0.807] | 0.671 [0.645, 0.696] | 0.490 [0.466, 0.514] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.561 [0.544, 0.579] | 0.311 [0.283, 0.338] | 0.844 [0.821, 0.864] | 0.691 [0.656, 0.726] | 0.429 [0.399, 0.458] |
| six-head small ResNet, AdamW, UPGrad | 0.579 [0.560, 0.598] | 0.422 [0.391, 0.449] | 0.756 [0.733, 0.781] | 0.660 [0.634, 0.688] | 0.515 [0.487, 0.540] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 149 | 247 | 80 | 272 |
| six-head small ResNet, AdamW, MGDA | 239 | 157 | 139 | 213 |
| six-head small ResNet, AdamW, MGDA-GN | 203 | 193 | 122 | 230 |
| six-head small ResNet, AdamW, MGDA-LN | 163 | 233 | 87 | 265 |
| six-head small ResNet, AdamW, MGDA-LGN | 185 | 211 | 121 | 231 |
| six-head small ResNet, AdamW, SVD-PGA | 153 | 243 | 75 | 277 |
| six-head small ResNet, AdamW, OSNMF-PGA | 123 | 273 | 55 | 297 |
| six-head small ResNet, AdamW, UPGrad | 167 | 229 | 86 | 266 |
