# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.913 [0.901, 0.925] |
| six-head small ResNet, SGD, MGDA | 0.877 [0.861, 0.893] |
| six-head small ResNet, SGD, MGDA-GN | 0.874 [0.859, 0.888] |
| six-head small ResNet, SGD, MGDA-LN | 0.857 [0.841, 0.872] |
| six-head small ResNet, SGD, MGDA-LGN | 0.887 [0.873, 0.900] |
| six-head small ResNet, SGD, SVD-PGA | 0.861 [0.845, 0.877] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.875 [0.859, 0.889] |
| six-head small ResNet, SGD, UPGrad | 0.851 [0.836, 0.866] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 1.000 | 0.947 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.864 | 0.874 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.968 | 0.988 |
| six-head small ResNet, SGD, LS | Vidal | 0.820 | 0.840 |
| six-head small ResNet, SGD, MGDA | Baco | 0.980 | 0.988 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.740 | 0.853 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.944 | 0.959 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.844 | 0.730 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.935 | 0.971 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.812 | 0.822 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.960 | 0.920 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.788 | 0.785 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.867 | 0.911 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.796 | 0.892 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.984 | 0.842 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.780 | 0.789 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.980 | 0.953 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.816 | 0.850 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.944 | 0.979 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.808 | 0.771 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.935 | 0.947 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.800 | 0.813 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.948 | 0.967 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.760 | 0.725 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.976 | 0.953 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.804 | 0.807 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.960 | 0.941 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.760 | 0.792 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.887 | 0.991 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.816 | 0.810 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.908 | 0.950 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.792 | 0.695 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 248 | 0 | 0 | 0 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 216 | 3 | 31 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 0 | 242 | 8 |
| six-head small ResNet, SGD, LS | Vidal | 14 | 31 | 0 | 205 |
| six-head small ResNet, SGD, MGDA | Baco | 243 | 0 | 1 | 4 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 185 | 5 | 60 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 0 | 236 | 14 |
| six-head small ResNet, SGD, MGDA | Vidal | 3 | 32 | 4 | 211 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 232 | 0 | 15 | 1 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 203 | 3 | 44 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 7 | 43 | 3 | 197 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 215 | 0 | 29 | 4 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 199 | 7 | 44 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 0 | 246 | 4 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 21 | 24 | 10 | 195 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 243 | 0 | 0 | 5 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 204 | 4 | 42 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 1 | 236 | 13 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 12 | 35 | 1 | 202 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 232 | 0 | 0 | 16 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 200 | 4 | 46 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 1 | 2 | 237 | 10 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 12 | 44 | 4 | 190 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 242 | 0 | 5 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 201 | 9 | 40 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 12 | 47 | 1 | 190 |
| six-head small ResNet, SGD, UPGrad | Baco | 220 | 0 | 0 | 28 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 204 | 10 | 36 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 227 | 23 |
| six-head small ResNet, SGD, UPGrad | Vidal | 2 | 48 | 2 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.592 [0.579, 0.604] | 0.667 [0.647, 0.682] | 0.554 [0.535, 0.572] | 0.436 [0.424, 0.447] | 0.527 [0.513, 0.539] |
| six-head small ResNet, SGD, MGDA | 0.557 [0.541, 0.574] | 0.451 [0.424, 0.475] | 0.613 [0.592, 0.633] | 0.376 [0.357, 0.394] | 0.410 [0.388, 0.430] |
| six-head small ResNet, SGD, MGDA-GN | 0.598 [0.576, 0.620] | 0.741 [0.706, 0.776] | 0.523 [0.495, 0.550] | 0.446 [0.428, 0.465] | 0.557 [0.535, 0.579] |
| six-head small ResNet, SGD, MGDA-LN | 0.626 [0.612, 0.639] | 0.635 [0.612, 0.659] | 0.621 [0.604, 0.637] | 0.464 [0.450, 0.479] | 0.536 [0.521, 0.552] |
| six-head small ResNet, SGD, MGDA-LGN | 0.555 [0.531, 0.579] | 0.624 [0.580, 0.671] | 0.519 [0.491, 0.548] | 0.402 [0.380, 0.424] | 0.488 [0.460, 0.517] |
| six-head small ResNet, SGD, SVD-PGA | 0.571 [0.548, 0.594] | 0.706 [0.663, 0.749] | 0.501 [0.475, 0.527] | 0.423 [0.403, 0.442] | 0.529 [0.504, 0.554] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.592 [0.574, 0.611] | 0.753 [0.718, 0.788] | 0.509 [0.487, 0.531] | 0.442 [0.427, 0.458] | 0.557 [0.537, 0.578] |
| six-head small ResNet, SGD, UPGrad | 0.583 [0.567, 0.599] | 0.675 [0.643, 0.702] | 0.535 [0.517, 0.554] | 0.429 [0.414, 0.444] | 0.524 [0.505, 0.542] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 170 | 85 | 220 | 273 |
| six-head small ResNet, SGD, MGDA | 115 | 140 | 191 | 302 |
| six-head small ResNet, SGD, MGDA-GN | 189 | 66 | 235 | 258 |
| six-head small ResNet, SGD, MGDA-LN | 162 | 93 | 187 | 306 |
| six-head small ResNet, SGD, MGDA-LGN | 159 | 96 | 237 | 256 |
| six-head small ResNet, SGD, SVD-PGA | 180 | 75 | 246 | 247 |
| six-head small ResNet, SGD, OSNMF-PGA | 192 | 63 | 242 | 251 |
| six-head small ResNet, SGD, UPGrad | 172 | 83 | 229 | 264 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.635 [0.621, 0.649] | 0.664 [0.645, 0.680] | 0.625 [0.608, 0.644] | 0.379 [0.367, 0.393] | 0.483 [0.469, 0.496] |
| six-head small ResNet, SGD, MGDA | 0.637 [0.622, 0.652] | 0.449 [0.422, 0.473] | 0.702 [0.683, 0.720] | 0.342 [0.323, 0.361] | 0.389 [0.367, 0.409] |
| six-head small ResNet, SGD, MGDA-GN | 0.682 [0.666, 0.699] | 0.738 [0.703, 0.777] | 0.663 [0.644, 0.683] | 0.431 [0.412, 0.449] | 0.544 [0.522, 0.567] |
| six-head small ResNet, SGD, MGDA-LN | 0.657 [0.643, 0.671] | 0.633 [0.609, 0.656] | 0.666 [0.650, 0.683] | 0.395 [0.380, 0.411] | 0.486 [0.470, 0.504] |
| six-head small ResNet, SGD, MGDA-LGN | 0.611 [0.590, 0.633] | 0.621 [0.578, 0.668] | 0.608 [0.584, 0.633] | 0.353 [0.331, 0.376] | 0.450 [0.423, 0.478] |
| six-head small ResNet, SGD, SVD-PGA | 0.668 [0.651, 0.685] | 0.703 [0.660, 0.746] | 0.656 [0.637, 0.675] | 0.414 [0.394, 0.433] | 0.521 [0.495, 0.547] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.685 [0.669, 0.700] | 0.750 [0.715, 0.785] | 0.663 [0.647, 0.679] | 0.434 [0.417, 0.451] | 0.550 [0.528, 0.572] |
| six-head small ResNet, SGD, UPGrad | 0.653 [0.640, 0.667] | 0.672 [0.641, 0.703] | 0.647 [0.632, 0.662] | 0.396 [0.382, 0.411] | 0.499 [0.480, 0.517] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 170 | 86 | 278 | 464 |
| six-head small ResNet, SGD, MGDA | 115 | 141 | 221 | 521 |
| six-head small ResNet, SGD, MGDA-GN | 189 | 67 | 250 | 492 |
| six-head small ResNet, SGD, MGDA-LN | 162 | 94 | 248 | 494 |
| six-head small ResNet, SGD, MGDA-LGN | 159 | 97 | 291 | 451 |
| six-head small ResNet, SGD, SVD-PGA | 180 | 76 | 255 | 487 |
| six-head small ResNet, SGD, OSNMF-PGA | 192 | 64 | 250 | 492 |
| six-head small ResNet, SGD, UPGrad | 172 | 84 | 262 | 480 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.664 [0.647, 0.681] | 0.614 [0.590, 0.636] | 0.753 [0.726, 0.781] | 0.815 [0.797, 0.832] | 0.700 [0.682, 0.717] |
| six-head small ResNet, SGD, MGDA | 0.657 [0.642, 0.671] | 0.678 [0.661, 0.695] | 0.620 [0.593, 0.648] | 0.759 [0.745, 0.773] | 0.716 [0.703, 0.729] |
| six-head small ResNet, SGD, MGDA-GN | 0.648 [0.631, 0.665] | 0.631 [0.608, 0.655] | 0.679 [0.657, 0.701] | 0.776 [0.762, 0.789] | 0.696 [0.678, 0.714] |
| six-head small ResNet, SGD, MGDA-LN | 0.661 [0.645, 0.677] | 0.598 [0.576, 0.619] | 0.773 [0.748, 0.798] | 0.823 [0.806, 0.841] | 0.693 [0.676, 0.710] |
| six-head small ResNet, SGD, MGDA-LGN | 0.689 [0.674, 0.704] | 0.700 [0.680, 0.719] | 0.670 [0.645, 0.695] | 0.789 [0.776, 0.803] | 0.742 [0.727, 0.756] |
| six-head small ResNet, SGD, SVD-PGA | 0.655 [0.638, 0.673] | 0.626 [0.603, 0.650] | 0.706 [0.684, 0.729] | 0.790 [0.777, 0.805] | 0.699 [0.680, 0.717] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.667 [0.651, 0.682] | 0.639 [0.620, 0.659] | 0.717 [0.693, 0.742] | 0.800 [0.785, 0.814] | 0.710 [0.695, 0.726] |
| six-head small ResNet, SGD, UPGrad | 0.675 [0.660, 0.689] | 0.622 [0.603, 0.641] | 0.770 [0.745, 0.792] | 0.827 [0.811, 0.841] | 0.710 [0.694, 0.724] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 391 | 246 | 89 | 272 |
| six-head small ResNet, SGD, MGDA | 432 | 205 | 137 | 224 |
| six-head small ResNet, SGD, MGDA-GN | 402 | 235 | 116 | 245 |
| six-head small ResNet, SGD, MGDA-LN | 381 | 256 | 82 | 279 |
| six-head small ResNet, SGD, MGDA-LGN | 446 | 191 | 119 | 242 |
| six-head small ResNet, SGD, SVD-PGA | 399 | 238 | 106 | 255 |
| six-head small ResNet, SGD, OSNMF-PGA | 407 | 230 | 102 | 259 |
| six-head small ResNet, SGD, UPGrad | 396 | 241 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.578 [0.555, 0.599] | 0.407 [0.374, 0.439] | 0.770 [0.741, 0.798] | 0.665 [0.633, 0.698] | 0.505 [0.472, 0.535] |
| six-head small ResNet, SGD, MGDA | 0.556 [0.536, 0.575] | 0.485 [0.457, 0.510] | 0.636 [0.608, 0.665] | 0.600 [0.577, 0.623] | 0.536 [0.514, 0.558] |
| six-head small ResNet, SGD, MGDA-GN | 0.583 [0.566, 0.602] | 0.487 [0.460, 0.518] | 0.690 [0.668, 0.710] | 0.639 [0.618, 0.660] | 0.553 [0.529, 0.577] |
| six-head small ResNet, SGD, MGDA-LN | 0.568 [0.548, 0.588] | 0.371 [0.341, 0.402] | 0.790 [0.761, 0.815] | 0.665 [0.632, 0.700] | 0.476 [0.445, 0.506] |
| six-head small ResNet, SGD, MGDA-LGN | 0.611 [0.592, 0.630] | 0.545 [0.518, 0.573] | 0.685 [0.659, 0.710] | 0.661 [0.640, 0.682] | 0.598 [0.575, 0.620] |
| six-head small ResNet, SGD, SVD-PGA | 0.587 [0.570, 0.604] | 0.472 [0.442, 0.500] | 0.716 [0.696, 0.739] | 0.652 [0.629, 0.676] | 0.548 [0.522, 0.572] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.574, 0.610] | 0.465 [0.437, 0.492] | 0.733 [0.707, 0.756] | 0.662 [0.639, 0.686] | 0.546 [0.523, 0.570] |
| six-head small ResNet, SGD, UPGrad | 0.587 [0.570, 0.607] | 0.407 [0.379, 0.434] | 0.790 [0.767, 0.815] | 0.685 [0.658, 0.714] | 0.510 [0.484, 0.538] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 161 | 235 | 81 | 271 |
| six-head small ResNet, SGD, MGDA | 192 | 204 | 128 | 224 |
| six-head small ResNet, SGD, MGDA-GN | 193 | 203 | 109 | 243 |
| six-head small ResNet, SGD, MGDA-LN | 147 | 249 | 74 | 278 |
| six-head small ResNet, SGD, MGDA-LGN | 216 | 180 | 111 | 241 |
| six-head small ResNet, SGD, SVD-PGA | 187 | 209 | 100 | 252 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 212 | 94 | 258 |
| six-head small ResNet, SGD, UPGrad | 161 | 235 | 74 | 278 |
