# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.372 [0.354, 0.390] |
| six-head small ResNet, SGD, MGDA | 0.847 [0.832, 0.863] |
| six-head small ResNet, SGD, MGDA-GN | 0.781 [0.763, 0.798] |
| six-head small ResNet, SGD, MGDA-LN | 0.785 [0.768, 0.803] |
| six-head small ResNet, SGD, MGDA-LGN | 0.836 [0.821, 0.851] |
| six-head small ResNet, SGD, SVD-PGA | 0.830 [0.815, 0.844] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.869 [0.853, 0.885] |
| six-head small ResNet, SGD, UPGrad | 0.877 [0.863, 0.892] |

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
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.976 | 0.893 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.656 | 0.891 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.972 | 0.859 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.740 | 0.712 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.948 | 0.880 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.924 | 0.736 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.952 | 0.872 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.496 | 0.861 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.907 | 0.996 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.872 | 0.793 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.940 | 0.925 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.756 | 0.778 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.907 | 0.815 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.880 | 0.932 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.956 | 0.945 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.764 | 0.820 |

Confusion counts (rows = true variety, columns = predicted):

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
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 164 | 24 | 62 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 29 | 20 | 16 | 185 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 235 | 0 | 5 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 3 | 231 | 8 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 8 | 238 | 4 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 29 | 75 | 22 | 124 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 225 | 0 | 7 | 16 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 218 | 1 | 31 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 8 | 235 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 49 | 11 | 189 |
| six-head small ResNet, SGD, UPGrad | Baco | 225 | 0 | 8 | 15 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 11 | 220 | 1 | 18 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 2 | 0 | 239 | 9 |
| six-head small ResNet, SGD, UPGrad | Vidal | 38 | 16 | 5 | 191 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.515 [0.515, 0.515] | 0.671 [0.671, 0.671] | 0.434 [0.434, 0.434] | 0.380 [0.380, 0.380] | 0.485 [0.485, 0.485] |
| six-head small ResNet, SGD, MGDA | 0.640 [0.626, 0.654] | 0.545 [0.522, 0.565] | 0.690 [0.671, 0.708] | 0.476 [0.458, 0.493] | 0.508 [0.490, 0.526] |
| six-head small ResNet, SGD, MGDA-GN | 0.603 [0.586, 0.619] | 0.663 [0.627, 0.694] | 0.572 [0.554, 0.590] | 0.445 [0.427, 0.460] | 0.532 [0.510, 0.552] |
| six-head small ResNet, SGD, MGDA-LN | 0.624 [0.607, 0.640] | 0.655 [0.624, 0.686] | 0.609 [0.588, 0.629] | 0.464 [0.447, 0.481] | 0.543 [0.523, 0.563] |
| six-head small ResNet, SGD, MGDA-LGN | 0.578 [0.561, 0.592] | 0.667 [0.639, 0.690] | 0.531 [0.511, 0.552] | 0.424 [0.410, 0.437] | 0.518 [0.502, 0.534] |
| six-head small ResNet, SGD, SVD-PGA | 0.631 [0.615, 0.647] | 0.608 [0.580, 0.631] | 0.643 [0.621, 0.663] | 0.468 [0.450, 0.486] | 0.529 [0.510, 0.548] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.660 [0.646, 0.675] | 0.596 [0.569, 0.620] | 0.694 [0.675, 0.712] | 0.502 [0.483, 0.520] | 0.545 [0.525, 0.563] |
| six-head small ResNet, SGD, UPGrad | 0.624 [0.607, 0.640] | 0.690 [0.659, 0.722] | 0.590 [0.570, 0.609] | 0.466 [0.449, 0.482] | 0.556 [0.536, 0.577] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 84 | 279 | 214 |
| six-head small ResNet, SGD, MGDA | 139 | 116 | 153 | 340 |
| six-head small ResNet, SGD, MGDA-GN | 169 | 86 | 211 | 282 |
| six-head small ResNet, SGD, MGDA-LN | 167 | 88 | 193 | 300 |
| six-head small ResNet, SGD, MGDA-LGN | 170 | 85 | 231 | 262 |
| six-head small ResNet, SGD, SVD-PGA | 155 | 100 | 176 | 317 |
| six-head small ResNet, SGD, OSNMF-PGA | 152 | 103 | 151 | 342 |
| six-head small ResNet, SGD, UPGrad | 176 | 79 | 202 | 291 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.485 [0.485, 0.485] | 0.668 [0.668, 0.668] | 0.422 [0.422, 0.422] | 0.285 [0.285, 0.285] | 0.400 [0.400, 0.400] |
| six-head small ResNet, SGD, MGDA | 0.729 [0.718, 0.740] | 0.543 [0.520, 0.566] | 0.794 [0.780, 0.806] | 0.476 [0.457, 0.495] | 0.507 [0.488, 0.525] |
| six-head small ResNet, SGD, MGDA-GN | 0.653 [0.638, 0.668] | 0.660 [0.625, 0.691] | 0.651 [0.633, 0.668] | 0.395 [0.378, 0.411] | 0.494 [0.473, 0.514] |
| six-head small ResNet, SGD, MGDA-LN | 0.689 [0.674, 0.704] | 0.652 [0.625, 0.684] | 0.702 [0.685, 0.720] | 0.430 [0.412, 0.449] | 0.519 [0.498, 0.540] |
| six-head small ResNet, SGD, MGDA-LGN | 0.579 [0.564, 0.595] | 0.668 [0.641, 0.691] | 0.549 [0.531, 0.567] | 0.338 [0.326, 0.351] | 0.449 [0.433, 0.465] |
| six-head small ResNet, SGD, SVD-PGA | 0.718 [0.704, 0.731] | 0.605 [0.578, 0.629] | 0.757 [0.741, 0.772] | 0.463 [0.443, 0.482] | 0.525 [0.503, 0.543] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.741 [0.729, 0.753] | 0.594 [0.566, 0.617] | 0.792 [0.780, 0.805] | 0.497 [0.477, 0.515] | 0.541 [0.520, 0.560] |
| six-head small ResNet, SGD, UPGrad | 0.703 [0.689, 0.716] | 0.688 [0.656, 0.719] | 0.709 [0.694, 0.724] | 0.449 [0.432, 0.466] | 0.543 [0.522, 0.564] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 85 | 429 | 313 |
| six-head small ResNet, SGD, MGDA | 139 | 117 | 153 | 589 |
| six-head small ResNet, SGD, MGDA-GN | 169 | 87 | 259 | 483 |
| six-head small ResNet, SGD, MGDA-LN | 167 | 89 | 221 | 521 |
| six-head small ResNet, SGD, MGDA-LGN | 171 | 85 | 335 | 407 |
| six-head small ResNet, SGD, SVD-PGA | 155 | 101 | 180 | 562 |
| six-head small ResNet, SGD, OSNMF-PGA | 152 | 104 | 154 | 588 |
| six-head small ResNet, SGD, UPGrad | 176 | 80 | 216 | 526 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.493 [0.488, 0.498] | 0.425 [0.418, 0.433] | 0.612 [0.612, 0.612] | 0.659 [0.655, 0.663] | 0.517 [0.510, 0.524] |
| six-head small ResNet, SGD, MGDA | 0.665 [0.650, 0.680] | 0.655 [0.636, 0.673] | 0.684 [0.662, 0.706] | 0.785 [0.773, 0.798] | 0.714 [0.699, 0.728] |
| six-head small ResNet, SGD, MGDA-GN | 0.652 [0.639, 0.665] | 0.615 [0.600, 0.630] | 0.717 [0.695, 0.740] | 0.794 [0.779, 0.807] | 0.693 [0.680, 0.705] |
| six-head small ResNet, SGD, MGDA-LN | 0.659 [0.642, 0.677] | 0.600 [0.578, 0.623] | 0.765 [0.734, 0.792] | 0.818 [0.799, 0.837] | 0.692 [0.673, 0.711] |
| six-head small ResNet, SGD, MGDA-LGN | 0.624 [0.605, 0.643] | 0.595 [0.571, 0.619] | 0.676 [0.643, 0.709] | 0.764 [0.744, 0.783] | 0.669 [0.650, 0.688] |
| six-head small ResNet, SGD, SVD-PGA | 0.666 [0.651, 0.680] | 0.684 [0.664, 0.703] | 0.634 [0.615, 0.654] | 0.768 [0.757, 0.778] | 0.724 [0.709, 0.737] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.683 [0.672, 0.695] | 0.771 [0.757, 0.786] | 0.529 [0.510, 0.548] | 0.743 [0.734, 0.752] | 0.757 [0.747, 0.767] |
| six-head small ResNet, SGD, UPGrad | 0.670 [0.657, 0.683] | 0.622 [0.604, 0.639] | 0.756 [0.737, 0.776] | 0.818 [0.806, 0.830] | 0.707 [0.693, 0.720] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 271 | 366 | 140 | 221 |
| six-head small ResNet, SGD, MGDA | 417 | 220 | 114 | 247 |
| six-head small ResNet, SGD, MGDA-GN | 392 | 245 | 102 | 259 |
| six-head small ResNet, SGD, MGDA-LN | 382 | 255 | 85 | 276 |
| six-head small ResNet, SGD, MGDA-LGN | 379 | 258 | 117 | 244 |
| six-head small ResNet, SGD, SVD-PGA | 436 | 201 | 132 | 229 |
| six-head small ResNet, SGD, OSNMF-PGA | 491 | 146 | 170 | 191 |
| six-head small ResNet, SGD, UPGrad | 396 | 241 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.505 [0.505, 0.505] | 0.412 [0.412, 0.412] | 0.611 [0.611, 0.611] | 0.543 [0.543, 0.543] | 0.468 [0.468, 0.468] |
| six-head small ResNet, SGD, MGDA | 0.578 [0.559, 0.595] | 0.467 [0.442, 0.495] | 0.702 [0.679, 0.724] | 0.638 [0.616, 0.658] | 0.539 [0.516, 0.562] |
| six-head small ResNet, SGD, MGDA-GN | 0.556 [0.540, 0.572] | 0.396 [0.374, 0.419] | 0.736 [0.713, 0.759] | 0.628 [0.604, 0.651] | 0.486 [0.464, 0.507] |
| six-head small ResNet, SGD, MGDA-LN | 0.580 [0.559, 0.602] | 0.407 [0.376, 0.437] | 0.776 [0.747, 0.807] | 0.671 [0.638, 0.705] | 0.506 [0.476, 0.535] |
| six-head small ResNet, SGD, MGDA-LGN | 0.540 [0.516, 0.564] | 0.404 [0.371, 0.437] | 0.693 [0.659, 0.724] | 0.597 [0.565, 0.631] | 0.482 [0.451, 0.513] |
| six-head small ResNet, SGD, SVD-PGA | 0.599 [0.583, 0.615] | 0.558 [0.535, 0.581] | 0.645 [0.625, 0.665] | 0.639 [0.622, 0.654] | 0.596 [0.576, 0.614] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.575, 0.606] | 0.634 [0.611, 0.657] | 0.543 [0.520, 0.565] | 0.609 [0.595, 0.623] | 0.621 [0.604, 0.637] |
| six-head small ResNet, SGD, UPGrad | 0.584 [0.568, 0.599] | 0.414 [0.391, 0.439] | 0.776 [0.756, 0.795] | 0.675 [0.653, 0.697] | 0.513 [0.491, 0.535] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 163 | 233 | 137 | 215 |
| six-head small ResNet, SGD, MGDA | 185 | 211 | 105 | 247 |
| six-head small ResNet, SGD, MGDA-GN | 157 | 239 | 93 | 259 |
| six-head small ResNet, SGD, MGDA-LN | 161 | 235 | 79 | 273 |
| six-head small ResNet, SGD, MGDA-LGN | 160 | 236 | 108 | 244 |
| six-head small ResNet, SGD, SVD-PGA | 221 | 175 | 125 | 227 |
| six-head small ResNet, SGD, OSNMF-PGA | 251 | 145 | 161 | 191 |
| six-head small ResNet, SGD, UPGrad | 164 | 232 | 79 | 273 |
