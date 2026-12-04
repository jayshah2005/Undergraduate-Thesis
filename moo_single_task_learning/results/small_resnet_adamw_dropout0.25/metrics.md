# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.869 [0.853, 0.885] |
| six-head small ResNet, AdamW, MGDA | 0.830 [0.813, 0.847] |
| six-head small ResNet, AdamW, MGDA-GN | 0.684 [0.664, 0.703] |
| six-head small ResNet, AdamW, MGDA-LN | 0.868 [0.851, 0.884] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.758 [0.740, 0.775] |
| six-head small ResNet, AdamW, SVD-PGA | 0.742 [0.728, 0.757] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.741 [0.726, 0.757] |
| six-head small ResNet, AdamW, UPGrad | 0.915 [0.904, 0.925] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.823 | 0.990 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.876 | 0.836 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.944 | 0.971 |
| six-head small ResNet, AdamW, LS | Vidal | 0.832 | 0.725 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.960 | 0.793 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.832 | 0.863 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.892 | 0.991 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.636 | 0.685 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.883 | 0.592 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.528 | 0.746 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.880 | 0.690 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.448 | 0.848 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.867 | 0.935 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.744 | 0.959 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.984 | 0.872 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.876 | 0.750 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.810 | 0.756 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.680 | 0.846 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.892 | 0.717 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.648 | 0.736 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.851 | 0.628 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.736 | 0.995 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.968 | 0.661 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.416 | 0.937 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.778 | 0.839 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.772 | 0.712 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.804 | 0.688 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.612 | 0.746 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.976 | 0.927 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.892 | 0.881 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.988 | 0.972 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.804 | 0.874 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 204 | 2 | 7 | 35 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 219 | 0 | 31 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 1 | 236 | 13 |
| six-head small ResNet, AdamW, LS | Vidal | 2 | 40 | 0 | 208 |
| six-head small ResNet, AdamW, MGDA | Baco | 238 | 0 | 0 | 10 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 4 | 208 | 0 | 38 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 2 | 0 | 223 | 25 |
| six-head small ResNet, AdamW, MGDA | Vidal | 56 | 33 | 2 | 159 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 219 | 23 | 4 | 2 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 51 | 132 | 50 | 17 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 28 | 1 | 220 | 1 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 72 | 21 | 45 | 112 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 215 | 0 | 11 | 22 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0 | 186 | 17 | 47 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0 | 0 | 246 | 4 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 15 | 8 | 8 | 219 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 201 | 0 | 29 | 18 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 3 | 170 | 38 | 39 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 26 | 0 | 223 | 1 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 36 | 31 | 21 | 162 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 211 | 1 | 33 | 3 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 42 | 184 | 22 | 2 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 6 | 0 | 242 | 2 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 77 | 0 | 69 | 104 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 193 | 0 | 36 | 19 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 13 | 193 | 13 | 31 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 3 | 44 | 201 | 2 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 21 | 34 | 42 | 153 |
| six-head small ResNet, AdamW, UPGrad | Baco | 242 | 0 | 6 | 0 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0 | 223 | 1 | 26 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 19 | 30 | 0 | 201 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.572 [0.555, 0.588] | 0.690 [0.667, 0.714] | 0.511 [0.489, 0.533] | 0.422 [0.408, 0.436] | 0.524 [0.507, 0.540] |
| six-head small ResNet, AdamW, MGDA | 0.572 [0.553, 0.591] | 0.612 [0.580, 0.643] | 0.552 [0.531, 0.574] | 0.414 [0.397, 0.432] | 0.494 [0.472, 0.515] |
| six-head small ResNet, AdamW, MGDA-GN | 0.606 [0.590, 0.622] | 0.722 [0.694, 0.749] | 0.546 [0.525, 0.566] | 0.451 [0.436, 0.465] | 0.555 [0.538, 0.572] |
| six-head small ResNet, AdamW, MGDA-LN | 0.595 [0.579, 0.610] | 0.651 [0.624, 0.675] | 0.566 [0.546, 0.586] | 0.437 [0.422, 0.451] | 0.523 [0.505, 0.539] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.604 [0.592, 0.616] | 0.616 [0.596, 0.635] | 0.598 [0.584, 0.613] | 0.442 [0.431, 0.454] | 0.515 [0.501, 0.528] |
| six-head small ResNet, AdamW, SVD-PGA | 0.535 [0.521, 0.548] | 0.718 [0.702, 0.737] | 0.440 [0.422, 0.458] | 0.399 [0.389, 0.408] | 0.513 [0.501, 0.524] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.598 [0.583, 0.611] | 0.694 [0.678, 0.710] | 0.548 [0.527, 0.568] | 0.443 [0.431, 0.455] | 0.540 [0.529, 0.552] |
| six-head small ResNet, AdamW, UPGrad | 0.580 [0.564, 0.596] | 0.718 [0.690, 0.741] | 0.509 [0.491, 0.529] | 0.431 [0.417, 0.444] | 0.538 [0.522, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 176 | 79 | 241 | 252 |
| six-head small ResNet, AdamW, MGDA | 156 | 99 | 221 | 272 |
| six-head small ResNet, AdamW, MGDA-GN | 184 | 71 | 224 | 269 |
| six-head small ResNet, AdamW, MGDA-LN | 166 | 89 | 214 | 279 |
| six-head small ResNet, AdamW, MGDA-LGN | 157 | 98 | 198 | 295 |
| six-head small ResNet, AdamW, SVD-PGA | 183 | 72 | 276 | 217 |
| six-head small ResNet, AdamW, OSNMF-PGA | 177 | 78 | 223 | 270 |
| six-head small ResNet, AdamW, UPGrad | 183 | 72 | 242 | 251 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.642 [0.627, 0.657] | 0.688 [0.660, 0.711] | 0.627 [0.609, 0.646] | 0.389 [0.374, 0.403] | 0.496 [0.480, 0.513] |
| six-head small ResNet, AdamW, MGDA | 0.667 [0.653, 0.681] | 0.609 [0.578, 0.641] | 0.687 [0.671, 0.704] | 0.402 [0.384, 0.420] | 0.484 [0.464, 0.505] |
| six-head small ResNet, AdamW, MGDA-GN | 0.658 [0.642, 0.672] | 0.723 [0.695, 0.750] | 0.636 [0.617, 0.654] | 0.407 [0.391, 0.421] | 0.520 [0.503, 0.537] |
| six-head small ResNet, AdamW, MGDA-LN | 0.679 [0.666, 0.692] | 0.648 [0.621, 0.672] | 0.690 [0.675, 0.706] | 0.419 [0.404, 0.435] | 0.509 [0.491, 0.526] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.634 [0.623, 0.645] | 0.613 [0.594, 0.633] | 0.642 [0.629, 0.654] | 0.371 [0.360, 0.382] | 0.462 [0.448, 0.475] |
| six-head small ResNet, AdamW, SVD-PGA | 0.576 [0.564, 0.588] | 0.715 [0.699, 0.730] | 0.528 [0.512, 0.543] | 0.343 [0.334, 0.352] | 0.464 [0.453, 0.474] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.611 [0.597, 0.625] | 0.691 [0.676, 0.707] | 0.584 [0.565, 0.602] | 0.364 [0.353, 0.376] | 0.477 [0.465, 0.489] |
| six-head small ResNet, AdamW, UPGrad | 0.674 [0.660, 0.687] | 0.715 [0.688, 0.738] | 0.660 [0.644, 0.675] | 0.421 [0.406, 0.435] | 0.530 [0.513, 0.545] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 176 | 80 | 277 | 465 |
| six-head small ResNet, AdamW, MGDA | 156 | 100 | 232 | 510 |
| six-head small ResNet, AdamW, MGDA-GN | 185 | 71 | 270 | 472 |
| six-head small ResNet, AdamW, MGDA-LN | 166 | 90 | 230 | 512 |
| six-head small ResNet, AdamW, MGDA-LGN | 157 | 99 | 266 | 476 |
| six-head small ResNet, AdamW, SVD-PGA | 183 | 73 | 350 | 392 |
| six-head small ResNet, AdamW, OSNMF-PGA | 177 | 79 | 309 | 433 |
| six-head small ResNet, AdamW, UPGrad | 183 | 73 | 252 | 490 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.685 [0.674, 0.696] | 0.662 [0.650, 0.675] | 0.726 [0.704, 0.748] | 0.810 [0.798, 0.822] | 0.729 [0.718, 0.739] |
| six-head small ResNet, AdamW, MGDA | 0.635 [0.615, 0.655] | 0.641 [0.615, 0.666] | 0.626 [0.590, 0.665] | 0.751 [0.733, 0.772] | 0.692 [0.672, 0.710] |
| six-head small ResNet, AdamW, MGDA-GN | 0.662 [0.648, 0.676] | 0.589 [0.568, 0.609] | 0.792 [0.770, 0.812] | 0.833 [0.819, 0.847] | 0.690 [0.674, 0.705] |
| six-head small ResNet, AdamW, MGDA-LN | 0.645 [0.629, 0.660] | 0.562 [0.542, 0.581] | 0.792 [0.765, 0.817] | 0.827 [0.808, 0.845] | 0.669 [0.652, 0.685] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.646 [0.627, 0.664] | 0.582 [0.559, 0.604] | 0.759 [0.731, 0.787] | 0.810 [0.792, 0.829] | 0.678 [0.657, 0.697] |
| six-head small ResNet, AdamW, SVD-PGA | 0.684 [0.672, 0.696] | 0.659 [0.644, 0.675] | 0.729 [0.709, 0.748] | 0.811 [0.799, 0.822] | 0.727 [0.715, 0.739] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.658 [0.643, 0.674] | 0.623 [0.603, 0.644] | 0.720 [0.698, 0.742] | 0.797 [0.783, 0.811] | 0.700 [0.684, 0.715] |
| six-head small ResNet, AdamW, UPGrad | 0.680 [0.667, 0.693] | 0.637 [0.620, 0.653] | 0.756 [0.734, 0.776] | 0.822 [0.807, 0.835] | 0.718 [0.705, 0.730] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 422 | 215 | 99 | 262 |
| six-head small ResNet, AdamW, MGDA | 408 | 229 | 135 | 226 |
| six-head small ResNet, AdamW, MGDA-GN | 375 | 262 | 75 | 286 |
| six-head small ResNet, AdamW, MGDA-LN | 358 | 279 | 75 | 286 |
| six-head small ResNet, AdamW, MGDA-LGN | 371 | 266 | 87 | 274 |
| six-head small ResNet, AdamW, SVD-PGA | 420 | 217 | 98 | 263 |
| six-head small ResNet, AdamW, OSNMF-PGA | 397 | 240 | 101 | 260 |
| six-head small ResNet, AdamW, UPGrad | 406 | 231 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.595 [0.582, 0.610] | 0.465 [0.444, 0.485] | 0.741 [0.722, 0.764] | 0.669 [0.650, 0.690] | 0.548 [0.531, 0.566] |
| six-head small ResNet, AdamW, MGDA | 0.553 [0.528, 0.580] | 0.477 [0.442, 0.513] | 0.639 [0.602, 0.679] | 0.598 [0.568, 0.631] | 0.531 [0.501, 0.561] |
| six-head small ResNet, AdamW, MGDA-GN | 0.571 [0.552, 0.590] | 0.359 [0.328, 0.389] | 0.810 [0.790, 0.830] | 0.679 [0.649, 0.708] | 0.469 [0.438, 0.499] |
| six-head small ResNet, AdamW, MGDA-LN | 0.547 [0.528, 0.566] | 0.313 [0.285, 0.341] | 0.810 [0.781, 0.838] | 0.649 [0.613, 0.685] | 0.422 [0.392, 0.452] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.561 [0.540, 0.582] | 0.371 [0.341, 0.404] | 0.776 [0.747, 0.804] | 0.650 [0.615, 0.683] | 0.473 [0.441, 0.504] |
| six-head small ResNet, AdamW, SVD-PGA | 0.592 [0.576, 0.610] | 0.455 [0.429, 0.480] | 0.747 [0.727, 0.767] | 0.669 [0.648, 0.691] | 0.541 [0.519, 0.564] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.564 [0.545, 0.584] | 0.412 [0.381, 0.442] | 0.736 [0.713, 0.759] | 0.637 [0.611, 0.664] | 0.500 [0.472, 0.529] |
| six-head small ResNet, AdamW, UPGrad | 0.588 [0.571, 0.606] | 0.422 [0.396, 0.447] | 0.776 [0.753, 0.798] | 0.679 [0.653, 0.706] | 0.520 [0.495, 0.543] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 184 | 212 | 91 | 261 |
| six-head small ResNet, AdamW, MGDA | 189 | 207 | 127 | 225 |
| six-head small ResNet, AdamW, MGDA-GN | 142 | 254 | 67 | 285 |
| six-head small ResNet, AdamW, MGDA-LN | 124 | 272 | 67 | 285 |
| six-head small ResNet, AdamW, MGDA-LGN | 147 | 249 | 79 | 273 |
| six-head small ResNet, AdamW, SVD-PGA | 180 | 216 | 89 | 263 |
| six-head small ResNet, AdamW, OSNMF-PGA | 163 | 233 | 93 | 259 |
| six-head small ResNet, AdamW, UPGrad | 167 | 229 | 79 | 273 |
