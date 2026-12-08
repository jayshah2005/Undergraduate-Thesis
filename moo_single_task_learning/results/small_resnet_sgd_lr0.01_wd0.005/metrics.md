# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.902 [0.888, 0.916] |
| six-head small ResNet, SGD, MGDA | 0.872 [0.857, 0.886] |
| six-head small ResNet, SGD, MGDA-GN | 0.891 [0.879, 0.903] |
| six-head small ResNet, SGD, MGDA-LN | 0.851 [0.837, 0.866] |
| six-head small ResNet, SGD, MGDA-LGN | 0.885 [0.873, 0.897] |
| six-head small ResNet, SGD, SVD-PGA | 0.898 [0.887, 0.909] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.896 [0.883, 0.909] |
| six-head small ResNet, SGD, UPGrad | 0.878 [0.863, 0.891] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.964 | 0.937 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.892 | 0.861 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.960 | 0.980 |
| six-head small ResNet, SGD, LS | Vidal | 0.792 | 0.828 |
| six-head small ResNet, SGD, MGDA | Baco | 0.988 | 0.980 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.752 | 0.783 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.968 | 0.988 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.780 | 0.741 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.895 | 0.982 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.900 | 0.827 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.972 | 0.903 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.796 | 0.861 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.923 | 0.923 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.800 | 0.873 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.896 | 0.953 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.784 | 0.685 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.996 | 0.936 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.788 | 0.857 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.956 | 0.948 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.800 | 0.794 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.968 | 0.972 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.868 | 0.828 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.960 | 0.968 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.796 | 0.826 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.964 | 0.976 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.872 | 0.813 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.960 | 0.984 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.817 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.952 | 0.987 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.772 | 0.814 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.968 | 0.968 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.820 | 0.754 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 239 | 0 | 0 | 9 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 223 | 3 | 24 |
| six-head small ResNet, SGD, LS | Chardonnay | 1 | 1 | 240 | 8 |
| six-head small ResNet, SGD, LS | Vidal | 15 | 35 | 2 | 198 |
| six-head small ResNet, SGD, MGDA | Baco | 245 | 0 | 0 | 3 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 188 | 2 | 60 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 3 | 242 | 5 |
| six-head small ResNet, SGD, MGDA | Vidal | 5 | 49 | 1 | 195 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 222 | 0 | 21 | 5 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 225 | 5 | 20 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 4 | 47 | 0 | 199 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 229 | 0 | 3 | 16 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 200 | 2 | 48 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 0 | 224 | 26 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 19 | 29 | 6 | 196 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 247 | 0 | 0 | 1 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 197 | 12 | 41 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 1 | 0 | 239 | 10 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 16 | 33 | 1 | 200 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 240 | 0 | 1 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 217 | 7 | 26 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 7 | 44 | 0 | 199 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 239 | 0 | 1 | 8 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 218 | 3 | 29 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 1 | 2 | 240 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 5 | 48 | 0 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 236 | 0 | 2 | 10 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 193 | 5 | 52 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 3 | 0 | 242 | 5 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 44 | 1 | 205 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.591 [0.575, 0.607] | 0.733 [0.706, 0.761] | 0.517 [0.499, 0.535] | 0.440 [0.427, 0.453] | 0.550 [0.533, 0.566] |
| six-head small ResNet, SGD, MGDA | 0.615 [0.596, 0.634] | 0.616 [0.584, 0.643] | 0.615 [0.592, 0.639] | 0.452 [0.434, 0.472] | 0.522 [0.501, 0.541] |
| six-head small ResNet, SGD, MGDA-GN | 0.591 [0.576, 0.606] | 0.757 [0.729, 0.784] | 0.505 [0.489, 0.523] | 0.442 [0.429, 0.455] | 0.558 [0.542, 0.574] |
| six-head small ResNet, SGD, MGDA-LN | 0.612 [0.600, 0.624] | 0.678 [0.663, 0.694] | 0.578 [0.562, 0.594] | 0.454 [0.443, 0.466] | 0.544 [0.532, 0.556] |
| six-head small ResNet, SGD, MGDA-LGN | 0.599 [0.580, 0.618] | 0.733 [0.698, 0.769] | 0.529 [0.507, 0.550] | 0.446 [0.430, 0.462] | 0.555 [0.534, 0.576] |
| six-head small ResNet, SGD, SVD-PGA | 0.575 [0.560, 0.590] | 0.694 [0.675, 0.714] | 0.513 [0.495, 0.533] | 0.424 [0.413, 0.437] | 0.527 [0.513, 0.540] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.618 [0.598, 0.639] | 0.788 [0.753, 0.824] | 0.529 [0.505, 0.554] | 0.464 [0.447, 0.482] | 0.584 [0.563, 0.606] |
| six-head small ResNet, SGD, UPGrad | 0.575 [0.559, 0.591] | 0.745 [0.710, 0.780] | 0.487 [0.469, 0.503] | 0.429 [0.415, 0.443] | 0.544 [0.525, 0.563] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 187 | 68 | 238 | 255 |
| six-head small ResNet, SGD, MGDA | 157 | 98 | 190 | 303 |
| six-head small ResNet, SGD, MGDA-GN | 193 | 62 | 244 | 249 |
| six-head small ResNet, SGD, MGDA-LN | 173 | 82 | 208 | 285 |
| six-head small ResNet, SGD, MGDA-LGN | 187 | 68 | 232 | 261 |
| six-head small ResNet, SGD, SVD-PGA | 177 | 78 | 240 | 253 |
| six-head small ResNet, SGD, OSNMF-PGA | 201 | 54 | 232 | 261 |
| six-head small ResNet, SGD, UPGrad | 190 | 65 | 253 | 240 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.689 [0.677, 0.701] | 0.730 [0.703, 0.762] | 0.675 [0.662, 0.689] | 0.437 [0.424, 0.451] | 0.547 [0.530, 0.565] |
| six-head small ResNet, SGD, MGDA | 0.695 [0.679, 0.710] | 0.613 [0.586, 0.641] | 0.724 [0.705, 0.743] | 0.434 [0.413, 0.454] | 0.508 [0.486, 0.530] |
| six-head small ResNet, SGD, MGDA-GN | 0.656 [0.642, 0.670] | 0.754 [0.727, 0.781] | 0.623 [0.608, 0.639] | 0.408 [0.395, 0.422] | 0.529 [0.512, 0.546] |
| six-head small ResNet, SGD, MGDA-LN | 0.670 [0.656, 0.683] | 0.676 [0.660, 0.691] | 0.668 [0.651, 0.686] | 0.413 [0.400, 0.427] | 0.513 [0.499, 0.526] |
| six-head small ResNet, SGD, MGDA-LGN | 0.637 [0.619, 0.653] | 0.730 [0.695, 0.770] | 0.605 [0.585, 0.623] | 0.390 [0.373, 0.405] | 0.508 [0.487, 0.529] |
| six-head small ResNet, SGD, SVD-PGA | 0.668 [0.655, 0.680] | 0.691 [0.668, 0.711] | 0.660 [0.646, 0.675] | 0.413 [0.399, 0.426] | 0.517 [0.501, 0.531] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.701 [0.685, 0.717] | 0.785 [0.750, 0.824] | 0.673 [0.655, 0.690] | 0.453 [0.436, 0.471] | 0.574 [0.552, 0.597] |
| six-head small ResNet, SGD, UPGrad | 0.633 [0.620, 0.645] | 0.742 [0.707, 0.773] | 0.596 [0.582, 0.608] | 0.388 [0.374, 0.400] | 0.509 [0.490, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 187 | 69 | 241 | 501 |
| six-head small ResNet, SGD, MGDA | 157 | 99 | 205 | 537 |
| six-head small ResNet, SGD, MGDA-GN | 193 | 63 | 280 | 462 |
| six-head small ResNet, SGD, MGDA-LN | 173 | 83 | 246 | 496 |
| six-head small ResNet, SGD, MGDA-LGN | 187 | 69 | 293 | 449 |
| six-head small ResNet, SGD, SVD-PGA | 177 | 79 | 252 | 490 |
| six-head small ResNet, SGD, OSNMF-PGA | 201 | 55 | 243 | 499 |
| six-head small ResNet, SGD, UPGrad | 190 | 66 | 300 | 442 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.654 [0.640, 0.668] | 0.592 [0.575, 0.609] | 0.765 [0.740, 0.789] | 0.816 [0.799, 0.834] | 0.686 [0.672, 0.700] |
| six-head small ResNet, SGD, MGDA | 0.680 [0.665, 0.694] | 0.728 [0.710, 0.746] | 0.596 [0.573, 0.618] | 0.761 [0.749, 0.772] | 0.744 [0.731, 0.757] |
| six-head small ResNet, SGD, MGDA-GN | 0.661 [0.650, 0.672] | 0.575 [0.560, 0.589] | 0.814 [0.795, 0.831] | 0.845 [0.832, 0.858] | 0.684 [0.672, 0.696] |
| six-head small ResNet, SGD, MGDA-LN | 0.674 [0.661, 0.687] | 0.611 [0.593, 0.628] | 0.787 [0.770, 0.803] | 0.835 [0.824, 0.846] | 0.705 [0.692, 0.719] |
| six-head small ResNet, SGD, MGDA-LGN | 0.659 [0.646, 0.672] | 0.606 [0.590, 0.622] | 0.753 [0.729, 0.778] | 0.813 [0.797, 0.827] | 0.694 [0.681, 0.706] |
| six-head small ResNet, SGD, SVD-PGA | 0.686 [0.675, 0.697] | 0.661 [0.647, 0.675] | 0.731 [0.712, 0.751] | 0.813 [0.801, 0.825] | 0.729 [0.718, 0.739] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.685 [0.676, 0.694] | 0.680 [0.669, 0.691] | 0.695 [0.681, 0.709] | 0.797 [0.789, 0.806] | 0.734 [0.725, 0.742] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.655, 0.682] | 0.634 [0.619, 0.650] | 0.729 [0.706, 0.753] | 0.805 [0.791, 0.819] | 0.709 [0.697, 0.722] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 377 | 260 | 85 | 276 |
| six-head small ResNet, SGD, MGDA | 464 | 173 | 146 | 215 |
| six-head small ResNet, SGD, MGDA-GN | 366 | 271 | 67 | 294 |
| six-head small ResNet, SGD, MGDA-LN | 389 | 248 | 77 | 284 |
| six-head small ResNet, SGD, MGDA-LGN | 386 | 251 | 89 | 272 |
| six-head small ResNet, SGD, SVD-PGA | 421 | 216 | 97 | 264 |
| six-head small ResNet, SGD, OSNMF-PGA | 433 | 204 | 110 | 251 |
| six-head small ResNet, SGD, UPGrad | 404 | 233 | 98 | 263 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.557 [0.540, 0.576] | 0.356 [0.331, 0.381] | 0.784 [0.759, 0.810] | 0.650 [0.618, 0.682] | 0.460 [0.435, 0.486] |
| six-head small ResNet, SGD, MGDA | 0.588 [0.571, 0.607] | 0.568 [0.543, 0.593] | 0.611 [0.588, 0.634] | 0.622 [0.604, 0.640] | 0.594 [0.573, 0.614] |
| six-head small ResNet, SGD, MGDA-GN | 0.563 [0.548, 0.578] | 0.321 [0.298, 0.346] | 0.835 [0.815, 0.852] | 0.686 [0.658, 0.713] | 0.437 [0.414, 0.462] |
| six-head small ResNet, SGD, MGDA-LN | 0.588 [0.574, 0.604] | 0.396 [0.374, 0.422] | 0.804 [0.784, 0.824] | 0.695 [0.672, 0.719] | 0.505 [0.483, 0.528] |
| six-head small ResNet, SGD, MGDA-LGN | 0.561 [0.544, 0.578] | 0.376 [0.354, 0.399] | 0.770 [0.747, 0.793] | 0.648 [0.620, 0.674] | 0.476 [0.452, 0.498] |
| six-head small ResNet, SGD, SVD-PGA | 0.594 [0.579, 0.608] | 0.455 [0.432, 0.477] | 0.750 [0.727, 0.770] | 0.672 [0.650, 0.694] | 0.542 [0.523, 0.562] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.592 [0.582, 0.604] | 0.487 [0.470, 0.505] | 0.710 [0.696, 0.724] | 0.654 [0.641, 0.668] | 0.559 [0.543, 0.574] |
| six-head small ResNet, SGD, UPGrad | 0.571 [0.553, 0.588] | 0.414 [0.389, 0.439] | 0.747 [0.722, 0.770] | 0.648 [0.622, 0.673] | 0.505 [0.481, 0.528] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 141 | 255 | 76 | 276 |
| six-head small ResNet, SGD, MGDA | 225 | 171 | 137 | 215 |
| six-head small ResNet, SGD, MGDA-GN | 127 | 269 | 58 | 294 |
| six-head small ResNet, SGD, MGDA-LN | 157 | 239 | 69 | 283 |
| six-head small ResNet, SGD, MGDA-LGN | 149 | 247 | 81 | 271 |
| six-head small ResNet, SGD, SVD-PGA | 180 | 216 | 88 | 264 |
| six-head small ResNet, SGD, OSNMF-PGA | 193 | 203 | 102 | 250 |
| six-head small ResNet, SGD, UPGrad | 164 | 232 | 89 | 263 |
