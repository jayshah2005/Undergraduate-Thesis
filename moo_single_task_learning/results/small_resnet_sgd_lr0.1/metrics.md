# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.372 [0.354, 0.390] |
| six-head small ResNet, SGD, MGDA | 0.847 [0.832, 0.863] |
| six-head small ResNet, SGD, MGDA-GN | 0.781 [0.763, 0.798] |
| six-head small ResNet, SGD, MGDA-LN | 0.785 [0.768, 0.803] |
| six-head small ResNet, SGD, MGDA-LGN | 0.856 [0.842, 0.869] |
| six-head small ResNet, SGD, SVD-PGA | 0.863 [0.850, 0.876] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.868 [0.851, 0.884] |
| six-head small ResNet, SGD, UPGrad | 0.875 [0.860, 0.889] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.613 | 0.420 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.212 | 0.495 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.080 | 0.833 |
| six-head small ResNet, SGD, LS | Vidal | 0.584 | 0.289 |
| six-head small ResNet, SGD, MGDA | Baco | 0.871 | 0.923 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.832 | 0.794 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.984 | 0.946 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.700 | 0.723 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.935 | 0.939 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.728 | 0.664 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.936 | 0.925 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.524 | 0.585 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.915 | 0.923 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.780 | 0.631 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.796 | 0.926 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.648 | 0.711 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.976 | 0.896 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.700 | 0.897 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.972 | 0.900 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.776 | 0.738 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.948 | 0.979 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.928 | 0.739 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.952 | 0.891 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.624 | 0.881 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.911 | 0.996 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.852 | 0.789 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.936 | 0.940 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.772 | 0.766 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.907 | 0.872 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.836 | 0.933 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.972 | 0.931 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.784 | 0.769 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 152 | 1 | 0 | 95 |
| six-head small ResNet, SGD, LS | Cab Franc | 55 | 53 | 2 | 140 |
| six-head small ResNet, SGD, LS | Chardonnay | 57 | 49 | 20 | 124 |
| six-head small ResNet, SGD, LS | Vidal | 98 | 4 | 2 | 146 |
| six-head small ResNet, SGD, MGDA | Baco | 216 | 0 | 1 | 31 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 208 | 10 | 32 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 0 | 246 | 4 |
| six-head small ResNet, SGD, MGDA | Vidal | 18 | 54 | 3 | 175 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 232 | 0 | 1 | 15 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 182 | 3 | 65 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 3 | 234 | 13 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 15 | 89 | 15 | 131 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 227 | 1 | 6 | 14 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 2 | 195 | 7 | 46 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 45 | 199 | 6 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 17 | 68 | 3 | 162 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 242 | 0 | 0 | 6 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 175 | 19 | 56 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 28 | 20 | 8 | 194 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 235 | 0 | 5 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 3 | 232 | 6 | 9 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 8 | 238 | 4 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 2 | 74 | 18 | 156 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 226 | 0 | 6 | 16 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 213 | 2 | 35 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 8 | 234 | 8 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 49 | 7 | 193 |
| six-head small ResNet, SGD, UPGrad | Baco | 225 | 0 | 8 | 15 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 209 | 4 | 37 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 243 | 7 |
| six-head small ResNet, SGD, UPGrad | Vidal | 33 | 15 | 6 | 196 |

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.515 [0.515, 0.515] | 0.671 [0.671, 0.671] | 0.434 [0.434, 0.434] | 0.380 [0.380, 0.380] | 0.485 [0.485, 0.485] |
| six-head small ResNet, SGD, MGDA | 0.640 [0.626, 0.654] | 0.545 [0.522, 0.565] | 0.690 [0.671, 0.708] | 0.476 [0.458, 0.493] | 0.508 [0.490, 0.526] |
| six-head small ResNet, SGD, MGDA-GN | 0.603 [0.586, 0.619] | 0.663 [0.627, 0.694] | 0.572 [0.554, 0.590] | 0.445 [0.427, 0.460] | 0.532 [0.510, 0.552] |
| six-head small ResNet, SGD, MGDA-LN | 0.624 [0.607, 0.640] | 0.655 [0.624, 0.686] | 0.609 [0.588, 0.629] | 0.464 [0.447, 0.481] | 0.543 [0.523, 0.563] |
| six-head small ResNet, SGD, MGDA-LGN | 0.643 [0.630, 0.656] | 0.592 [0.569, 0.616] | 0.669 [0.653, 0.688] | 0.481 [0.465, 0.497] | 0.531 [0.513, 0.548] |
| six-head small ResNet, SGD, SVD-PGA | 0.648 [0.634, 0.662] | 0.596 [0.569, 0.620] | 0.675 [0.657, 0.694] | 0.487 [0.470, 0.503] | 0.536 [0.517, 0.554] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.659 [0.644, 0.674] | 0.596 [0.569, 0.620] | 0.692 [0.673, 0.710] | 0.500 [0.482, 0.518] | 0.544 [0.523, 0.562] |
| six-head small ResNet, SGD, UPGrad | 0.619 [0.602, 0.636] | 0.682 [0.651, 0.718] | 0.586 [0.568, 0.605] | 0.460 [0.443, 0.477] | 0.550 [0.528, 0.571] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 84 | 279 | 214 |
| six-head small ResNet, SGD, MGDA | 139 | 116 | 153 | 340 |
| six-head small ResNet, SGD, MGDA-GN | 169 | 86 | 211 | 282 |
| six-head small ResNet, SGD, MGDA-LN | 167 | 88 | 193 | 300 |
| six-head small ResNet, SGD, MGDA-LGN | 151 | 104 | 163 | 330 |
| six-head small ResNet, SGD, SVD-PGA | 152 | 103 | 160 | 333 |
| six-head small ResNet, SGD, OSNMF-PGA | 152 | 103 | 152 | 341 |
| six-head small ResNet, SGD, UPGrad | 174 | 81 | 204 | 289 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.485 [0.485, 0.485] | 0.668 [0.668, 0.668] | 0.422 [0.422, 0.422] | 0.285 [0.285, 0.285] | 0.400 [0.400, 0.400] |
| six-head small ResNet, SGD, MGDA | 0.729 [0.718, 0.740] | 0.543 [0.520, 0.566] | 0.794 [0.780, 0.806] | 0.476 [0.457, 0.495] | 0.507 [0.488, 0.525] |
| six-head small ResNet, SGD, MGDA-GN | 0.653 [0.638, 0.668] | 0.660 [0.625, 0.691] | 0.651 [0.633, 0.668] | 0.395 [0.378, 0.411] | 0.494 [0.473, 0.514] |
| six-head small ResNet, SGD, MGDA-LN | 0.689 [0.674, 0.704] | 0.652 [0.625, 0.684] | 0.702 [0.685, 0.720] | 0.430 [0.412, 0.449] | 0.519 [0.498, 0.540] |
| six-head small ResNet, SGD, MGDA-LGN | 0.645 [0.631, 0.660] | 0.594 [0.570, 0.617] | 0.663 [0.647, 0.681] | 0.378 [0.363, 0.395] | 0.462 [0.445, 0.479] |
| six-head small ResNet, SGD, SVD-PGA | 0.731 [0.719, 0.742] | 0.594 [0.566, 0.617] | 0.779 [0.765, 0.791] | 0.481 [0.462, 0.498] | 0.531 [0.511, 0.549] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.741 [0.730, 0.753] | 0.594 [0.566, 0.617] | 0.792 [0.780, 0.805] | 0.497 [0.478, 0.515] | 0.541 [0.521, 0.559] |
| six-head small ResNet, SGD, UPGrad | 0.710 [0.697, 0.723] | 0.680 [0.648, 0.715] | 0.721 [0.708, 0.735] | 0.457 [0.440, 0.474] | 0.546 [0.526, 0.567] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 85 | 429 | 313 |
| six-head small ResNet, SGD, MGDA | 139 | 117 | 153 | 589 |
| six-head small ResNet, SGD, MGDA-GN | 169 | 87 | 259 | 483 |
| six-head small ResNet, SGD, MGDA-LN | 167 | 89 | 221 | 521 |
| six-head small ResNet, SGD, MGDA-LGN | 152 | 104 | 250 | 492 |
| six-head small ResNet, SGD, SVD-PGA | 152 | 104 | 164 | 578 |
| six-head small ResNet, SGD, OSNMF-PGA | 152 | 104 | 154 | 588 |
| six-head small ResNet, SGD, UPGrad | 174 | 82 | 207 | 535 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.493 [0.488, 0.498] | 0.425 [0.418, 0.433] | 0.612 [0.612, 0.612] | 0.659 [0.655, 0.663] | 0.517 [0.510, 0.524] |
| six-head small ResNet, SGD, MGDA | 0.665 [0.650, 0.680] | 0.655 [0.636, 0.673] | 0.684 [0.662, 0.706] | 0.785 [0.773, 0.798] | 0.714 [0.699, 0.728] |
| six-head small ResNet, SGD, MGDA-GN | 0.652 [0.639, 0.665] | 0.615 [0.600, 0.630] | 0.717 [0.695, 0.740] | 0.794 [0.779, 0.807] | 0.693 [0.680, 0.705] |
| six-head small ResNet, SGD, MGDA-LN | 0.659 [0.642, 0.677] | 0.600 [0.578, 0.623] | 0.765 [0.734, 0.792] | 0.818 [0.799, 0.837] | 0.692 [0.673, 0.711] |
| six-head small ResNet, SGD, MGDA-LGN | 0.619 [0.600, 0.636] | 0.546 [0.523, 0.568] | 0.748 [0.717, 0.778] | 0.793 [0.772, 0.813] | 0.647 [0.627, 0.665] |
| six-head small ResNet, SGD, SVD-PGA | 0.664 [0.650, 0.677] | 0.680 [0.661, 0.697] | 0.637 [0.618, 0.657] | 0.768 [0.757, 0.778] | 0.721 [0.708, 0.733] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.683 [0.671, 0.696] | 0.738 [0.722, 0.754] | 0.587 [0.565, 0.609] | 0.759 [0.750, 0.769] | 0.748 [0.738, 0.759] |
| six-head small ResNet, SGD, UPGrad | 0.679 [0.668, 0.690] | 0.650 [0.636, 0.664] | 0.731 [0.712, 0.751] | 0.810 [0.799, 0.821] | 0.721 [0.710, 0.732] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 271 | 366 | 140 | 221 |
| six-head small ResNet, SGD, MGDA | 417 | 220 | 114 | 247 |
| six-head small ResNet, SGD, MGDA-GN | 392 | 245 | 102 | 259 |
| six-head small ResNet, SGD, MGDA-LN | 382 | 255 | 85 | 276 |
| six-head small ResNet, SGD, MGDA-LGN | 348 | 289 | 91 | 270 |
| six-head small ResNet, SGD, SVD-PGA | 433 | 204 | 131 | 230 |
| six-head small ResNet, SGD, OSNMF-PGA | 470 | 167 | 149 | 212 |
| six-head small ResNet, SGD, UPGrad | 414 | 223 | 97 | 264 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.505 [0.505, 0.505] | 0.412 [0.412, 0.412] | 0.611 [0.611, 0.611] | 0.543 [0.543, 0.543] | 0.468 [0.468, 0.468] |
| six-head small ResNet, SGD, MGDA | 0.578 [0.559, 0.595] | 0.467 [0.442, 0.495] | 0.702 [0.679, 0.724] | 0.638 [0.616, 0.658] | 0.539 [0.516, 0.562] |
| six-head small ResNet, SGD, MGDA-GN | 0.556 [0.540, 0.572] | 0.396 [0.374, 0.419] | 0.736 [0.713, 0.759] | 0.628 [0.604, 0.651] | 0.486 [0.464, 0.507] |
| six-head small ResNet, SGD, MGDA-LN | 0.580 [0.559, 0.602] | 0.407 [0.376, 0.437] | 0.776 [0.747, 0.807] | 0.671 [0.638, 0.705] | 0.506 [0.476, 0.535] |
| six-head small ResNet, SGD, MGDA-LGN | 0.539 [0.517, 0.559] | 0.338 [0.308, 0.366] | 0.764 [0.733, 0.793] | 0.618 [0.580, 0.654] | 0.437 [0.406, 0.467] |
| six-head small ResNet, SGD, SVD-PGA | 0.596 [0.582, 0.611] | 0.551 [0.530, 0.573] | 0.648 [0.628, 0.668] | 0.637 [0.622, 0.653] | 0.591 [0.573, 0.608] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.574, 0.607] | 0.581 [0.556, 0.606] | 0.602 [0.580, 0.625] | 0.622 [0.605, 0.638] | 0.601 [0.582, 0.619] |
| six-head small ResNet, SGD, UPGrad | 0.591 [0.578, 0.604] | 0.449 [0.432, 0.470] | 0.750 [0.730, 0.767] | 0.669 [0.651, 0.688] | 0.538 [0.521, 0.555] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 163 | 233 | 137 | 215 |
| six-head small ResNet, SGD, MGDA | 185 | 211 | 105 | 247 |
| six-head small ResNet, SGD, MGDA-GN | 157 | 239 | 93 | 259 |
| six-head small ResNet, SGD, MGDA-LN | 161 | 235 | 79 | 273 |
| six-head small ResNet, SGD, MGDA-LGN | 134 | 262 | 83 | 269 |
| six-head small ResNet, SGD, SVD-PGA | 218 | 178 | 124 | 228 |
| six-head small ResNet, SGD, OSNMF-PGA | 230 | 166 | 140 | 212 |
| six-head small ResNet, SGD, UPGrad | 178 | 218 | 88 | 264 |
