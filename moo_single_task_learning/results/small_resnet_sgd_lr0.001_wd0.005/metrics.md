# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.912 [0.901, 0.924] |
| six-head small ResNet, SGD, MGDA | 0.859 [0.843, 0.874] |
| six-head small ResNet, SGD, MGDA-GN | 0.868 [0.853, 0.882] |
| six-head small ResNet, SGD, MGDA-LN | 0.873 [0.859, 0.886] |
| six-head small ResNet, SGD, MGDA-LGN | 0.885 [0.872, 0.897] |
| six-head small ResNet, SGD, SVD-PGA | 0.885 [0.871, 0.898] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.870 [0.855, 0.883] |
| six-head small ResNet, SGD, UPGrad | 0.887 [0.873, 0.900] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.968 | 0.920 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.936 | 0.848 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.948 | 0.988 |
| six-head small ResNet, SGD, LS | Vidal | 0.796 | 0.900 |
| six-head small ResNet, SGD, MGDA | Baco | 0.931 | 0.967 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.828 | 0.764 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.932 | 0.987 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.744 | 0.738 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.968 | 0.960 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.804 | 0.785 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.968 | 0.949 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.732 | 0.772 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.976 | 0.988 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.892 | 0.724 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.852 | 0.947 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.772 | 0.877 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.915 | 0.996 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.848 | 0.809 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.972 | 0.924 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.804 | 0.820 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.984 | 0.980 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.812 | 0.806 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.964 | 0.972 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.780 | 0.783 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.919 | 0.962 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.812 | 0.815 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.968 | 0.903 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.780 | 0.799 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.927 | 0.979 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.824 | 0.848 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.968 | 0.953 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.828 | 0.778 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 240 | 0 | 0 | 8 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 234 | 3 | 13 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 12 | 237 | 1 |
| six-head small ResNet, SGD, LS | Vidal | 21 | 30 | 0 | 199 |
| six-head small ResNet, SGD, MGDA | Baco | 231 | 0 | 1 | 16 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 207 | 2 | 41 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 1 | 7 | 233 | 9 |
| six-head small ResNet, SGD, MGDA | Vidal | 7 | 57 | 0 | 186 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 240 | 0 | 3 | 5 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 201 | 6 | 43 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 2 | 242 | 6 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 10 | 53 | 4 | 183 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 242 | 0 | 2 | 4 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 223 | 9 | 18 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 32 | 213 | 5 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 3 | 53 | 1 | 193 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 227 | 1 | 17 | 3 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 212 | 3 | 35 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 1 | 243 | 6 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 1 | 48 | 0 | 201 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 203 | 4 | 43 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 241 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 5 | 48 | 2 | 195 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 228 | 1 | 18 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 203 | 6 | 41 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 9 | 44 | 2 | 195 |
| six-head small ResNet, SGD, UPGrad | Baco | 230 | 0 | 9 | 9 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 206 | 2 | 42 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 242 | 8 |
| six-head small ResNet, SGD, UPGrad | Vidal | 5 | 37 | 1 | 207 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.574 [0.556, 0.591] | 0.776 [0.745, 0.808] | 0.469 [0.448, 0.491] | 0.430 [0.416, 0.444] | 0.554 [0.536, 0.572] |
| six-head small ResNet, SGD, MGDA | 0.563 [0.541, 0.583] | 0.455 [0.420, 0.494] | 0.619 [0.592, 0.643] | 0.382 [0.358, 0.406] | 0.415 [0.387, 0.443] |
| six-head small ResNet, SGD, MGDA-GN | 0.536 [0.517, 0.555] | 0.733 [0.698, 0.769] | 0.434 [0.412, 0.456] | 0.401 [0.387, 0.416] | 0.519 [0.499, 0.538] |
| six-head small ResNet, SGD, MGDA-LN | 0.599 [0.583, 0.614] | 0.690 [0.659, 0.718] | 0.552 [0.533, 0.570] | 0.443 [0.429, 0.457] | 0.540 [0.521, 0.557] |
| six-head small ResNet, SGD, MGDA-LGN | 0.560 [0.539, 0.582] | 0.733 [0.698, 0.769] | 0.471 [0.444, 0.497] | 0.417 [0.401, 0.434] | 0.532 [0.511, 0.553] |
| six-head small ResNet, SGD, SVD-PGA | 0.555 [0.535, 0.574] | 0.745 [0.710, 0.780] | 0.456 [0.434, 0.479] | 0.415 [0.399, 0.430] | 0.533 [0.512, 0.553] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.574 [0.555, 0.592] | 0.667 [0.631, 0.702] | 0.525 [0.503, 0.548] | 0.421 [0.403, 0.438] | 0.516 [0.493, 0.539] |
| six-head small ResNet, SGD, UPGrad | 0.584 [0.567, 0.600] | 0.710 [0.682, 0.733] | 0.519 [0.497, 0.540] | 0.433 [0.419, 0.447] | 0.538 [0.520, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 198 | 57 | 262 | 231 |
| six-head small ResNet, SGD, MGDA | 116 | 139 | 188 | 305 |
| six-head small ResNet, SGD, MGDA-GN | 187 | 68 | 279 | 214 |
| six-head small ResNet, SGD, MGDA-LN | 176 | 79 | 221 | 272 |
| six-head small ResNet, SGD, MGDA-LGN | 187 | 68 | 261 | 232 |
| six-head small ResNet, SGD, SVD-PGA | 190 | 65 | 268 | 225 |
| six-head small ResNet, SGD, OSNMF-PGA | 170 | 85 | 234 | 259 |
| six-head small ResNet, SGD, UPGrad | 181 | 74 | 237 | 256 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.629 [0.615, 0.643] | 0.773 [0.742, 0.805] | 0.580 [0.565, 0.594] | 0.388 [0.376, 0.401] | 0.517 [0.500, 0.534] |
| six-head small ResNet, SGD, MGDA | 0.625 [0.609, 0.641] | 0.453 [0.418, 0.492] | 0.685 [0.666, 0.701] | 0.331 [0.310, 0.354] | 0.383 [0.356, 0.410] |
| six-head small ResNet, SGD, MGDA-GN | 0.610 [0.594, 0.626] | 0.730 [0.695, 0.766] | 0.569 [0.550, 0.586] | 0.369 [0.354, 0.383] | 0.490 [0.471, 0.508] |
| six-head small ResNet, SGD, MGDA-LN | 0.675 [0.661, 0.689] | 0.688 [0.656, 0.715] | 0.671 [0.655, 0.686] | 0.419 [0.403, 0.435] | 0.521 [0.501, 0.539] |
| six-head small ResNet, SGD, MGDA-LGN | 0.625 [0.608, 0.642] | 0.730 [0.695, 0.766] | 0.589 [0.569, 0.609] | 0.380 [0.365, 0.397] | 0.500 [0.480, 0.520] |
| six-head small ResNet, SGD, SVD-PGA | 0.628 [0.612, 0.644] | 0.742 [0.707, 0.777] | 0.589 [0.570, 0.608] | 0.384 [0.369, 0.399] | 0.506 [0.486, 0.525] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.665 [0.649, 0.681] | 0.664 [0.625, 0.703] | 0.666 [0.648, 0.682] | 0.407 [0.389, 0.425] | 0.504 [0.481, 0.528] |
| six-head small ResNet, SGD, UPGrad | 0.682 [0.669, 0.695] | 0.707 [0.676, 0.734] | 0.674 [0.659, 0.689] | 0.428 [0.413, 0.442] | 0.533 [0.515, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 198 | 58 | 312 | 430 |
| six-head small ResNet, SGD, MGDA | 116 | 140 | 234 | 508 |
| six-head small ResNet, SGD, MGDA-GN | 187 | 69 | 320 | 422 |
| six-head small ResNet, SGD, MGDA-LN | 176 | 80 | 244 | 498 |
| six-head small ResNet, SGD, MGDA-LGN | 187 | 69 | 305 | 437 |
| six-head small ResNet, SGD, SVD-PGA | 190 | 66 | 305 | 437 |
| six-head small ResNet, SGD, OSNMF-PGA | 170 | 86 | 248 | 494 |
| six-head small ResNet, SGD, UPGrad | 181 | 75 | 242 | 500 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.674 [0.662, 0.685] | 0.617 [0.603, 0.631] | 0.776 [0.756, 0.795] | 0.829 [0.817, 0.842] | 0.707 [0.695, 0.719] |
| six-head small ResNet, SGD, MGDA | 0.653 [0.638, 0.670] | 0.617 [0.597, 0.637] | 0.717 [0.695, 0.742] | 0.794 [0.779, 0.810] | 0.694 [0.679, 0.711] |
| six-head small ResNet, SGD, MGDA-GN | 0.666 [0.652, 0.680] | 0.694 [0.678, 0.708] | 0.618 [0.593, 0.645] | 0.762 [0.750, 0.775] | 0.726 [0.714, 0.738] |
| six-head small ResNet, SGD, MGDA-LN | 0.654 [0.638, 0.670] | 0.636 [0.615, 0.656] | 0.687 [0.662, 0.712] | 0.782 [0.767, 0.797] | 0.701 [0.686, 0.717] |
| six-head small ResNet, SGD, MGDA-LGN | 0.681 [0.666, 0.695] | 0.648 [0.626, 0.669] | 0.740 [0.717, 0.762] | 0.815 [0.800, 0.828] | 0.722 [0.707, 0.737] |
| six-head small ResNet, SGD, SVD-PGA | 0.682 [0.669, 0.695] | 0.661 [0.644, 0.677] | 0.720 [0.701, 0.742] | 0.807 [0.795, 0.819] | 0.726 [0.714, 0.739] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.663 [0.648, 0.677] | 0.689 [0.670, 0.706] | 0.618 [0.593, 0.645] | 0.761 [0.747, 0.774] | 0.723 [0.710, 0.736] |
| six-head small ResNet, SGD, UPGrad | 0.663 [0.652, 0.675] | 0.597 [0.582, 0.611] | 0.781 [0.765, 0.798] | 0.828 [0.815, 0.840] | 0.693 [0.681, 0.705] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 393 | 244 | 81 | 280 |
| six-head small ResNet, SGD, MGDA | 393 | 244 | 102 | 259 |
| six-head small ResNet, SGD, MGDA-GN | 442 | 195 | 138 | 223 |
| six-head small ResNet, SGD, MGDA-LN | 405 | 232 | 113 | 248 |
| six-head small ResNet, SGD, MGDA-LGN | 413 | 224 | 94 | 267 |
| six-head small ResNet, SGD, SVD-PGA | 421 | 216 | 101 | 260 |
| six-head small ResNet, SGD, OSNMF-PGA | 439 | 198 | 138 | 223 |
| six-head small ResNet, SGD, UPGrad | 380 | 257 | 79 | 282 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.579 [0.564, 0.594] | 0.386 [0.364, 0.409] | 0.795 [0.776, 0.815] | 0.680 [0.656, 0.704] | 0.493 [0.471, 0.515] |
| six-head small ResNet, SGD, MGDA | 0.572 [0.553, 0.591] | 0.429 [0.402, 0.457] | 0.733 [0.710, 0.756] | 0.644 [0.619, 0.670] | 0.515 [0.489, 0.541] |
| six-head small ResNet, SGD, MGDA-GN | 0.572 [0.555, 0.588] | 0.518 [0.495, 0.540] | 0.634 [0.608, 0.659] | 0.614 [0.594, 0.633] | 0.562 [0.542, 0.580] |
| six-head small ResNet, SGD, MGDA-LN | 0.559 [0.539, 0.580] | 0.429 [0.399, 0.462] | 0.705 [0.679, 0.733] | 0.620 [0.594, 0.648] | 0.507 [0.480, 0.537] |
| six-head small ResNet, SGD, MGDA-LGN | 0.599 [0.582, 0.616] | 0.465 [0.437, 0.492] | 0.750 [0.727, 0.773] | 0.676 [0.653, 0.699] | 0.551 [0.527, 0.574] |
| six-head small ResNet, SGD, SVD-PGA | 0.594 [0.578, 0.610] | 0.467 [0.442, 0.490] | 0.736 [0.716, 0.756] | 0.665 [0.644, 0.686] | 0.549 [0.527, 0.570] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.570 [0.552, 0.587] | 0.513 [0.487, 0.535] | 0.634 [0.605, 0.659] | 0.611 [0.592, 0.631] | 0.558 [0.537, 0.578] |
| six-head small ResNet, SGD, UPGrad | 0.564 [0.549, 0.579] | 0.354 [0.331, 0.376] | 0.801 [0.784, 0.818] | 0.667 [0.641, 0.691] | 0.462 [0.438, 0.484] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 153 | 243 | 72 | 280 |
| six-head small ResNet, SGD, MGDA | 170 | 226 | 94 | 258 |
| six-head small ResNet, SGD, MGDA-GN | 205 | 191 | 129 | 223 |
| six-head small ResNet, SGD, MGDA-LN | 170 | 226 | 104 | 248 |
| six-head small ResNet, SGD, MGDA-LGN | 184 | 212 | 88 | 264 |
| six-head small ResNet, SGD, SVD-PGA | 185 | 211 | 93 | 259 |
| six-head small ResNet, SGD, OSNMF-PGA | 203 | 193 | 129 | 223 |
| six-head small ResNet, SGD, UPGrad | 140 | 256 | 70 | 282 |
