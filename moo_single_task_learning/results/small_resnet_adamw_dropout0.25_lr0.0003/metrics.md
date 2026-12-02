# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.892 [0.879, 0.905] |
| six-head small ResNet, AdamW, MGDA | 0.904 [0.892, 0.916] |
| six-head small ResNet, AdamW, MGDA-GN | 0.832 [0.817, 0.847] |
| six-head small ResNet, AdamW, MGDA-LN | 0.853 [0.837, 0.868] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.867 [0.851, 0.883] |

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
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.770 | 0.995 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.808 | 0.910 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.988 | 0.849 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.900 | 0.768 |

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
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 191 | 0 | 36 | 21 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 202 | 4 | 44 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 1 | 20 | 4 | 225 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.527 [0.511, 0.543] | 0.725 [0.702, 0.749] | 0.424 [0.404, 0.444] | 0.394 [0.383, 0.406] | 0.511 [0.497, 0.525] |
| six-head small ResNet, AdamW, MGDA | 0.604 [0.583, 0.626] | 0.604 [0.569, 0.635] | 0.604 [0.578, 0.633] | 0.441 [0.419, 0.462] | 0.510 [0.485, 0.532] |
| six-head small ResNet, AdamW, MGDA-GN | 0.559 [0.541, 0.576] | 0.663 [0.627, 0.698] | 0.505 [0.487, 0.525] | 0.409 [0.394, 0.425] | 0.506 [0.484, 0.527] |
| six-head small ResNet, AdamW, MGDA-LN | 0.588 [0.574, 0.602] | 0.831 [0.804, 0.859] | 0.462 [0.448, 0.477] | 0.444 [0.433, 0.455] | 0.579 [0.564, 0.594] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.529 [0.515, 0.544] | 0.824 [0.792, 0.855] | 0.377 [0.361, 0.391] | 0.406 [0.395, 0.417] | 0.544 [0.527, 0.560] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 185 | 70 | 284 | 209 |
| six-head small ResNet, AdamW, MGDA | 154 | 101 | 195 | 298 |
| six-head small ResNet, AdamW, MGDA-GN | 169 | 86 | 244 | 249 |
| six-head small ResNet, AdamW, MGDA-LN | 212 | 43 | 265 | 228 |
| six-head small ResNet, AdamW, MGDA-LGN | 210 | 45 | 307 | 186 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.604 [0.588, 0.620] | 0.723 [0.699, 0.746] | 0.563 [0.542, 0.584] | 0.363 [0.351, 0.376] | 0.484 [0.470, 0.499] |
| six-head small ResNet, AdamW, MGDA | 0.639 [0.622, 0.655] | 0.602 [0.566, 0.633] | 0.652 [0.633, 0.671] | 0.374 [0.355, 0.392] | 0.461 [0.438, 0.483] |
| six-head small ResNet, AdamW, MGDA-GN | 0.611 [0.597, 0.624] | 0.660 [0.625, 0.691] | 0.594 [0.580, 0.609] | 0.360 [0.345, 0.374] | 0.466 [0.446, 0.485] |
| six-head small ResNet, AdamW, MGDA-LN | 0.658 [0.645, 0.670] | 0.828 [0.801, 0.855] | 0.600 [0.585, 0.615] | 0.417 [0.404, 0.428] | 0.554 [0.539, 0.569] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.581 [0.567, 0.596] | 0.820 [0.789, 0.852] | 0.499 [0.484, 0.515] | 0.361 [0.350, 0.373] | 0.501 [0.485, 0.518] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 185 | 71 | 324 | 418 |
| six-head small ResNet, AdamW, MGDA | 154 | 102 | 258 | 484 |
| six-head small ResNet, AdamW, MGDA-GN | 169 | 87 | 301 | 441 |
| six-head small ResNet, AdamW, MGDA-LN | 212 | 44 | 297 | 445 |
| six-head small ResNet, AdamW, MGDA-LGN | 210 | 46 | 372 | 370 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.643 [0.628, 0.657] | 0.535 [0.516, 0.554] | 0.834 [0.812, 0.856] | 0.850 [0.832, 0.868] | 0.657 [0.640, 0.673] |
| six-head small ResNet, AdamW, MGDA | 0.681 [0.666, 0.695] | 0.694 [0.675, 0.713] | 0.659 [0.637, 0.681] | 0.782 [0.769, 0.795] | 0.735 [0.721, 0.749] |
| six-head small ResNet, AdamW, MGDA-GN | 0.665 [0.649, 0.681] | 0.604 [0.584, 0.625] | 0.773 [0.745, 0.801] | 0.824 [0.806, 0.843] | 0.697 [0.681, 0.714] |
| six-head small ResNet, AdamW, MGDA-LN | 0.672 [0.658, 0.686] | 0.662 [0.645, 0.681] | 0.690 [0.668, 0.715] | 0.790 [0.778, 0.803] | 0.721 [0.707, 0.734] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.621 [0.606, 0.635] | 0.535 [0.515, 0.554] | 0.773 [0.751, 0.792] | 0.806 [0.790, 0.821] | 0.643 [0.626, 0.659] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 341 | 296 | 60 | 301 |
| six-head small ResNet, AdamW, MGDA | 442 | 195 | 123 | 238 |
| six-head small ResNet, AdamW, MGDA-GN | 385 | 252 | 82 | 279 |
| six-head small ResNet, AdamW, MGDA-LN | 422 | 215 | 112 | 249 |
| six-head small ResNet, AdamW, MGDA-LGN | 341 | 296 | 82 | 279 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.545 [0.525, 0.564] | 0.273 [0.245, 0.303] | 0.852 [0.827, 0.875] | 0.675 [0.632, 0.715] | 0.388 [0.355, 0.422] |
| six-head small ResNet, AdamW, MGDA | 0.592 [0.575, 0.611] | 0.520 [0.492, 0.548] | 0.673 [0.648, 0.699] | 0.642 [0.621, 0.663] | 0.575 [0.552, 0.597] |
| six-head small ResNet, AdamW, MGDA-GN | 0.570 [0.549, 0.590] | 0.371 [0.341, 0.402] | 0.793 [0.764, 0.821] | 0.668 [0.633, 0.701] | 0.477 [0.447, 0.508] |
| six-head small ResNet, AdamW, MGDA-LN | 0.584 [0.567, 0.600] | 0.477 [0.452, 0.503] | 0.705 [0.682, 0.727] | 0.645 [0.623, 0.667] | 0.549 [0.525, 0.570] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.531 [0.515, 0.548] | 0.298 [0.273, 0.323] | 0.793 [0.770, 0.815] | 0.618 [0.586, 0.649] | 0.402 [0.374, 0.429] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 108 | 288 | 52 | 300 |
| six-head small ResNet, AdamW, MGDA | 206 | 190 | 115 | 237 |
| six-head small ResNet, AdamW, MGDA-GN | 147 | 249 | 73 | 279 |
| six-head small ResNet, AdamW, MGDA-LN | 189 | 207 | 104 | 248 |
| six-head small ResNet, AdamW, MGDA-LGN | 118 | 278 | 73 | 279 |
