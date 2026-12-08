# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.888 [0.873, 0.903] |
| six-head small ResNet, SGD, MGDA | 0.852 [0.836, 0.867] |
| six-head small ResNet, SGD, MGDA-GN | 0.865 [0.849, 0.880] |
| six-head small ResNet, SGD, MGDA-LN | 0.884 [0.870, 0.898] |
| six-head small ResNet, SGD, MGDA-LGN | 0.868 [0.853, 0.883] |
| six-head small ResNet, SGD, SVD-PGA | 0.840 [0.824, 0.855] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.851 [0.837, 0.866] |
| six-head small ResNet, SGD, UPGrad | 0.900 [0.888, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.911 | 0.869 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.864 | 0.947 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.960 | 0.945 |
| six-head small ResNet, SGD, LS | Vidal | 0.816 | 0.797 |
| six-head small ResNet, SGD, MGDA | Baco | 0.972 | 0.913 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.796 | 0.829 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.968 | 0.920 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.672 | 0.727 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 1.000 | 0.988 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.808 | 0.795 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.968 | 0.893 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.684 | 0.770 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.956 | 0.975 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.860 | 0.802 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.940 | 0.963 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.780 | 0.802 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.976 | 0.931 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.780 | 0.830 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.944 | 0.983 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.772 | 0.734 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.903 | 0.949 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.828 | 0.755 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.932 | 0.963 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.696 | 0.707 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.899 | 0.987 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.896 | 0.749 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.952 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.656 | 0.735 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.964 | 0.934 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.840 | 0.875 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.984 | 0.953 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.812 | 0.832 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 226 | 0 | 11 | 11 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 216 | 2 | 32 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, LS | Vidal | 34 | 11 | 1 | 204 |
| six-head small ResNet, SGD, MGDA | Baco | 241 | 0 | 0 | 7 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 199 | 2 | 49 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, MGDA | Vidal | 23 | 40 | 19 | 168 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 248 | 0 | 0 | 0 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 202 | 3 | 45 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 2 | 242 | 6 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 3 | 50 | 26 | 171 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 237 | 0 | 1 | 10 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 215 | 5 | 30 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 7 | 235 | 8 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 6 | 46 | 3 | 195 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 242 | 0 | 0 | 6 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 195 | 2 | 53 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 1 | 2 | 236 | 11 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 17 | 38 | 2 | 193 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 224 | 0 | 0 | 24 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 207 | 6 | 37 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 6 | 233 | 11 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 12 | 61 | 3 | 174 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 223 | 0 | 0 | 25 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 224 | 1 | 25 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 3 | 238 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 3 | 72 | 11 | 164 |
| six-head small ResNet, SGD, UPGrad | Baco | 239 | 0 | 7 | 2 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 210 | 3 | 37 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 2 | 0 | 246 | 2 |
| six-head small ResNet, SGD, UPGrad | Vidal | 15 | 30 | 2 | 203 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.604 [0.592, 0.616] | 0.651 [0.631, 0.667] | 0.580 [0.566, 0.596] | 0.445 [0.434, 0.457] | 0.529 [0.515, 0.541] |
| six-head small ResNet, SGD, MGDA | 0.611 [0.596, 0.624] | 0.561 [0.537, 0.580] | 0.637 [0.619, 0.655] | 0.444 [0.428, 0.459] | 0.496 [0.478, 0.511] |
| six-head small ResNet, SGD, MGDA-GN | 0.591 [0.574, 0.607] | 0.702 [0.671, 0.733] | 0.533 [0.513, 0.552] | 0.438 [0.422, 0.452] | 0.539 [0.519, 0.558] |
| six-head small ResNet, SGD, MGDA-LN | 0.631 [0.616, 0.644] | 0.675 [0.643, 0.702] | 0.609 [0.594, 0.623] | 0.471 [0.457, 0.485] | 0.555 [0.536, 0.572] |
| six-head small ResNet, SGD, MGDA-LGN | 0.594 [0.575, 0.611] | 0.671 [0.635, 0.702] | 0.554 [0.533, 0.574] | 0.437 [0.420, 0.454] | 0.529 [0.508, 0.549] |
| six-head small ResNet, SGD, SVD-PGA | 0.594 [0.586, 0.602] | 0.667 [0.647, 0.682] | 0.556 [0.548, 0.564] | 0.437 [0.429, 0.445] | 0.528 [0.516, 0.538] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.595 [0.578, 0.614] | 0.757 [0.722, 0.792] | 0.511 [0.493, 0.531] | 0.445 [0.430, 0.460] | 0.560 [0.540, 0.581] |
| six-head small ResNet, SGD, UPGrad | 0.603 [0.586, 0.620] | 0.761 [0.729, 0.788] | 0.521 [0.501, 0.542] | 0.451 [0.436, 0.466] | 0.566 [0.548, 0.584] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 166 | 89 | 207 | 286 |
| six-head small ResNet, SGD, MGDA | 143 | 112 | 179 | 314 |
| six-head small ResNet, SGD, MGDA-GN | 179 | 76 | 230 | 263 |
| six-head small ResNet, SGD, MGDA-LN | 172 | 83 | 193 | 300 |
| six-head small ResNet, SGD, MGDA-LGN | 171 | 84 | 220 | 273 |
| six-head small ResNet, SGD, SVD-PGA | 170 | 85 | 219 | 274 |
| six-head small ResNet, SGD, OSNMF-PGA | 193 | 62 | 241 | 252 |
| six-head small ResNet, SGD, UPGrad | 194 | 61 | 236 | 257 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.632 [0.620, 0.644] | 0.648 [0.629, 0.668] | 0.627 [0.613, 0.642] | 0.375 [0.363, 0.387] | 0.475 [0.461, 0.488] |
| six-head small ResNet, SGD, MGDA | 0.677 [0.664, 0.690] | 0.559 [0.535, 0.582] | 0.718 [0.704, 0.733] | 0.406 [0.389, 0.423] | 0.470 [0.452, 0.488] |
| six-head small ResNet, SGD, MGDA-GN | 0.691 [0.678, 0.703] | 0.699 [0.668, 0.730] | 0.689 [0.675, 0.702] | 0.437 [0.421, 0.451] | 0.538 [0.517, 0.557] |
| six-head small ResNet, SGD, MGDA-LN | 0.682 [0.670, 0.695] | 0.672 [0.641, 0.703] | 0.686 [0.674, 0.699] | 0.425 [0.410, 0.440] | 0.520 [0.501, 0.539] |
| six-head small ResNet, SGD, MGDA-LGN | 0.683 [0.668, 0.698] | 0.668 [0.637, 0.703] | 0.689 [0.673, 0.705] | 0.425 [0.408, 0.443] | 0.520 [0.498, 0.541] |
| six-head small ResNet, SGD, SVD-PGA | 0.692 [0.685, 0.699] | 0.664 [0.645, 0.680] | 0.702 [0.695, 0.709] | 0.435 [0.426, 0.444] | 0.526 [0.513, 0.536] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.688 [0.673, 0.703] | 0.754 [0.719, 0.789] | 0.666 [0.651, 0.681] | 0.438 [0.422, 0.454] | 0.554 [0.533, 0.575] |
| six-head small ResNet, SGD, UPGrad | 0.614 [0.599, 0.628] | 0.758 [0.730, 0.789] | 0.565 [0.547, 0.581] | 0.375 [0.362, 0.388] | 0.502 [0.486, 0.519] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 166 | 90 | 277 | 465 |
| six-head small ResNet, SGD, MGDA | 143 | 113 | 209 | 533 |
| six-head small ResNet, SGD, MGDA-GN | 179 | 77 | 231 | 511 |
| six-head small ResNet, SGD, MGDA-LN | 172 | 84 | 233 | 509 |
| six-head small ResNet, SGD, MGDA-LGN | 171 | 85 | 231 | 511 |
| six-head small ResNet, SGD, SVD-PGA | 170 | 86 | 221 | 521 |
| six-head small ResNet, SGD, OSNMF-PGA | 193 | 63 | 248 | 494 |
| six-head small ResNet, SGD, UPGrad | 194 | 62 | 323 | 419 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.658 [0.643, 0.673] | 0.600 [0.581, 0.619] | 0.762 [0.737, 0.787] | 0.816 [0.800, 0.833] | 0.691 [0.676, 0.707] |
| six-head small ResNet, SGD, MGDA | 0.661 [0.645, 0.676] | 0.680 [0.659, 0.697] | 0.629 [0.604, 0.657] | 0.764 [0.750, 0.778] | 0.719 [0.704, 0.733] |
| six-head small ResNet, SGD, MGDA-GN | 0.665 [0.651, 0.679] | 0.582 [0.565, 0.601] | 0.812 [0.789, 0.834] | 0.845 [0.829, 0.861] | 0.690 [0.675, 0.704] |
| six-head small ResNet, SGD, MGDA-LN | 0.661 [0.644, 0.677] | 0.637 [0.617, 0.658] | 0.704 [0.679, 0.729] | 0.791 [0.776, 0.807] | 0.706 [0.690, 0.722] |
| six-head small ResNet, SGD, MGDA-LGN | 0.649 [0.636, 0.662] | 0.608 [0.590, 0.623] | 0.723 [0.701, 0.745] | 0.795 [0.781, 0.808] | 0.689 [0.675, 0.702] |
| six-head small ResNet, SGD, SVD-PGA | 0.673 [0.659, 0.687] | 0.628 [0.611, 0.645] | 0.753 [0.734, 0.773] | 0.818 [0.806, 0.830] | 0.710 [0.696, 0.724] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.675 [0.664, 0.687] | 0.625 [0.612, 0.639] | 0.765 [0.742, 0.787] | 0.824 [0.811, 0.839] | 0.711 [0.700, 0.722] |
| six-head small ResNet, SGD, UPGrad | 0.683 [0.671, 0.695] | 0.637 [0.622, 0.653] | 0.765 [0.745, 0.787] | 0.827 [0.814, 0.840] | 0.720 [0.708, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 382 | 255 | 86 | 275 |
| six-head small ResNet, SGD, MGDA | 433 | 204 | 134 | 227 |
| six-head small ResNet, SGD, MGDA-GN | 371 | 266 | 68 | 293 |
| six-head small ResNet, SGD, MGDA-LN | 406 | 231 | 107 | 254 |
| six-head small ResNet, SGD, MGDA-LGN | 387 | 250 | 100 | 261 |
| six-head small ResNet, SGD, SVD-PGA | 400 | 237 | 89 | 272 |
| six-head small ResNet, SGD, OSNMF-PGA | 398 | 239 | 85 | 276 |
| six-head small ResNet, SGD, UPGrad | 406 | 231 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.560 [0.541, 0.580] | 0.366 [0.338, 0.396] | 0.778 [0.753, 0.804] | 0.650 [0.619, 0.682] | 0.468 [0.440, 0.498] |
| six-head small ResNet, SGD, MGDA | 0.571 [0.552, 0.591] | 0.510 [0.485, 0.535] | 0.639 [0.614, 0.665] | 0.614 [0.593, 0.637] | 0.557 [0.535, 0.579] |
| six-head small ResNet, SGD, MGDA-GN | 0.576 [0.560, 0.594] | 0.354 [0.328, 0.381] | 0.827 [0.804, 0.849] | 0.697 [0.668, 0.729] | 0.469 [0.443, 0.496] |
| six-head small ResNet, SGD, MGDA-LN | 0.564 [0.543, 0.586] | 0.424 [0.394, 0.455] | 0.722 [0.693, 0.747] | 0.632 [0.603, 0.659] | 0.508 [0.479, 0.536] |
| six-head small ResNet, SGD, MGDA-LGN | 0.555 [0.540, 0.571] | 0.391 [0.371, 0.414] | 0.739 [0.716, 0.761] | 0.628 [0.605, 0.651] | 0.482 [0.462, 0.504] |
| six-head small ResNet, SGD, SVD-PGA | 0.584 [0.568, 0.602] | 0.417 [0.389, 0.444] | 0.773 [0.753, 0.793] | 0.673 [0.650, 0.699] | 0.515 [0.490, 0.540] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.584 [0.571, 0.599] | 0.407 [0.386, 0.427] | 0.784 [0.761, 0.807] | 0.679 [0.656, 0.705] | 0.509 [0.490, 0.528] |
| six-head small ResNet, SGD, UPGrad | 0.591 [0.575, 0.607] | 0.419 [0.394, 0.444] | 0.784 [0.764, 0.804] | 0.686 [0.662, 0.710] | 0.520 [0.497, 0.543] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 145 | 251 | 78 | 274 |
| six-head small ResNet, SGD, MGDA | 202 | 194 | 127 | 225 |
| six-head small ResNet, SGD, MGDA-GN | 140 | 256 | 61 | 291 |
| six-head small ResNet, SGD, MGDA-LN | 168 | 228 | 98 | 254 |
| six-head small ResNet, SGD, MGDA-LGN | 155 | 241 | 92 | 260 |
| six-head small ResNet, SGD, SVD-PGA | 165 | 231 | 80 | 272 |
| six-head small ResNet, SGD, OSNMF-PGA | 161 | 235 | 76 | 276 |
| six-head small ResNet, SGD, UPGrad | 166 | 230 | 76 | 276 |
