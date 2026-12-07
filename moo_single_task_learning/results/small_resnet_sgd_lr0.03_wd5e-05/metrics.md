# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.857 [0.839, 0.875] |
| six-head small ResNet, SGD, MGDA | 0.838 [0.819, 0.857] |
| six-head small ResNet, SGD, MGDA-LN | 0.842 [0.825, 0.858] |
| six-head small ResNet, SGD, MGDA-LGN | 0.884 [0.868, 0.899] |
| six-head small ResNet, SGD, SVD-PGA | 0.847 [0.831, 0.863] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.842 [0.825, 0.858] |
| six-head small ResNet, SGD, UPGrad | 0.900 [0.889, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.927 | 0.931 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.696 | 0.941 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.948 | 0.905 |
| six-head small ResNet, SGD, LS | Vidal | 0.856 | 0.704 |
| six-head small ResNet, SGD, MGDA | Baco | 0.931 | 0.882 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.708 | 0.947 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.896 | 0.868 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.816 | 0.701 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.827 | 0.972 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.792 | 0.900 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.980 | 0.851 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.768 | 0.688 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.923 | 0.884 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.876 | 0.894 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.928 | 0.921 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.808 | 0.835 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.815 | 1.000 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.912 | 0.763 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.964 | 0.909 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.696 | 0.750 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.940 | 0.991 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.792 | 0.715 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.948 | 0.871 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.688 | 0.804 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.948 | 0.929 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.856 | 0.892 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.996 | 0.899 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.877 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 230 | 0 | 5 | 13 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 174 | 12 | 64 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 0 | 237 | 13 |
| six-head small ResNet, SGD, LS | Vidal | 17 | 11 | 8 | 214 |
| six-head small ResNet, SGD, MGDA | Baco | 231 | 0 | 10 | 7 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 177 | 16 | 57 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 1 | 2 | 224 | 23 |
| six-head small ResNet, SGD, MGDA | Vidal | 30 | 8 | 8 | 204 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 205 | 0 | 0 | 43 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 198 | 12 | 40 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 1 | 245 | 4 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 6 | 21 | 31 | 192 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 229 | 0 | 15 | 4 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 219 | 1 | 30 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 12 | 232 | 6 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 30 | 14 | 4 | 202 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 202 | 11 | 0 | 35 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 228 | 8 | 14 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0 | 60 | 16 | 174 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 233 | 0 | 15 | 0 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 198 | 16 | 36 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 7 | 237 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 2 | 72 | 4 | 172 |
| six-head small ResNet, SGD, UPGrad | Baco | 235 | 0 | 9 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 214 | 13 | 23 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 249 | 1 |
| six-head small ResNet, SGD, UPGrad | Vidal | 18 | 26 | 6 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.559 [0.544, 0.574] | 0.663 [0.639, 0.686] | 0.505 [0.487, 0.523] | 0.409 [0.397, 0.422] | 0.506 [0.489, 0.521] |
| six-head small ResNet, SGD, MGDA | 0.664 [0.654, 0.674] | 0.584 [0.561, 0.604] | 0.706 [0.694, 0.718] | 0.507 [0.493, 0.519] | 0.543 [0.527, 0.557] |
| six-head small ResNet, SGD, MGDA-LN | 0.594 [0.579, 0.607] | 0.741 [0.718, 0.761] | 0.517 [0.499, 0.536] | 0.443 [0.431, 0.454] | 0.554 [0.540, 0.568] |
| six-head small ResNet, SGD, MGDA-LGN | 0.559 [0.539, 0.578] | 0.557 [0.522, 0.592] | 0.560 [0.538, 0.582] | 0.396 [0.376, 0.416] | 0.463 [0.437, 0.487] |
| six-head small ResNet, SGD, SVD-PGA | 0.596 [0.582, 0.612] | 0.694 [0.667, 0.722] | 0.546 [0.527, 0.564] | 0.441 [0.427, 0.456] | 0.540 [0.521, 0.558] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.541 [0.524, 0.557] | 0.729 [0.702, 0.757] | 0.444 [0.422, 0.465] | 0.404 [0.391, 0.417] | 0.520 [0.504, 0.536] |
| six-head small ResNet, SGD, UPGrad | 0.615 [0.602, 0.630] | 0.745 [0.722, 0.769] | 0.548 [0.531, 0.564] | 0.460 [0.448, 0.473] | 0.569 [0.554, 0.585] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 169 | 86 | 244 | 249 |
| six-head small ResNet, SGD, MGDA | 149 | 106 | 145 | 348 |
| six-head small ResNet, SGD, MGDA-LN | 189 | 66 | 238 | 255 |
| six-head small ResNet, SGD, MGDA-LGN | 142 | 113 | 217 | 276 |
| six-head small ResNet, SGD, SVD-PGA | 177 | 78 | 224 | 269 |
| six-head small ResNet, SGD, OSNMF-PGA | 186 | 69 | 274 | 219 |
| six-head small ResNet, SGD, UPGrad | 190 | 65 | 223 | 270 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.590 [0.574, 0.606] | 0.660 [0.633, 0.684] | 0.566 [0.547, 0.586] | 0.344 [0.331, 0.358] | 0.452 [0.436, 0.468] |
| six-head small ResNet, SGD, MGDA | 0.713 [0.700, 0.725] | 0.582 [0.559, 0.602] | 0.759 [0.743, 0.774] | 0.454 [0.435, 0.472] | 0.510 [0.492, 0.527] |
| six-head small ResNet, SGD, MGDA-LN | 0.636 [0.623, 0.648] | 0.738 [0.715, 0.758] | 0.601 [0.585, 0.617] | 0.390 [0.378, 0.401] | 0.510 [0.496, 0.522] |
| six-head small ResNet, SGD, MGDA-LGN | 0.586 [0.568, 0.604] | 0.559 [0.523, 0.594] | 0.596 [0.574, 0.616] | 0.323 [0.305, 0.341] | 0.409 [0.387, 0.431] |
| six-head small ResNet, SGD, SVD-PGA | 0.694 [0.682, 0.707] | 0.691 [0.664, 0.719] | 0.695 [0.682, 0.709] | 0.439 [0.425, 0.455] | 0.537 [0.519, 0.555] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.622 [0.606, 0.637] | 0.727 [0.699, 0.750] | 0.586 [0.566, 0.605] | 0.377 [0.364, 0.390] | 0.497 [0.480, 0.512] |
| six-head small ResNet, SGD, UPGrad | 0.661 [0.647, 0.675] | 0.742 [0.715, 0.766] | 0.633 [0.617, 0.650] | 0.411 [0.398, 0.425] | 0.529 [0.513, 0.546] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 169 | 87 | 322 | 420 |
| six-head small ResNet, SGD, MGDA | 149 | 107 | 179 | 563 |
| six-head small ResNet, SGD, MGDA-LN | 189 | 67 | 296 | 446 |
| six-head small ResNet, SGD, MGDA-LGN | 143 | 113 | 300 | 442 |
| six-head small ResNet, SGD, SVD-PGA | 177 | 79 | 226 | 516 |
| six-head small ResNet, SGD, OSNMF-PGA | 186 | 70 | 307 | 435 |
| six-head small ResNet, SGD, UPGrad | 190 | 66 | 272 | 470 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.623 [0.608, 0.637] | 0.565 [0.545, 0.584] | 0.726 [0.706, 0.745] | 0.784 [0.770, 0.798] | 0.657 [0.641, 0.672] |
| six-head small ResNet, SGD, MGDA | 0.685 [0.671, 0.699] | 0.711 [0.695, 0.725] | 0.640 [0.612, 0.668] | 0.777 [0.763, 0.791] | 0.743 [0.731, 0.754] |
| six-head small ResNet, SGD, MGDA-LN | 0.657 [0.642, 0.673] | 0.611 [0.590, 0.631] | 0.740 [0.717, 0.762] | 0.805 [0.790, 0.820] | 0.695 [0.679, 0.711] |
| six-head small ResNet, SGD, MGDA-LGN | 0.629 [0.611, 0.647] | 0.504 [0.480, 0.526] | 0.850 [0.823, 0.878] | 0.856 [0.832, 0.880] | 0.634 [0.613, 0.654] |
| six-head small ResNet, SGD, SVD-PGA | 0.643 [0.628, 0.658] | 0.617 [0.598, 0.636] | 0.690 [0.665, 0.715] | 0.778 [0.763, 0.794] | 0.688 [0.673, 0.703] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.678 [0.663, 0.692] | 0.669 [0.651, 0.684] | 0.695 [0.670, 0.720] | 0.795 [0.781, 0.808] | 0.726 [0.713, 0.739] |
| six-head small ResNet, SGD, UPGrad | 0.657 [0.643, 0.671] | 0.576 [0.557, 0.593] | 0.801 [0.778, 0.823] | 0.836 [0.820, 0.852] | 0.682 [0.667, 0.697] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 360 | 277 | 99 | 262 |
| six-head small ResNet, SGD, MGDA | 453 | 184 | 130 | 231 |
| six-head small ResNet, SGD, MGDA-LN | 389 | 248 | 94 | 267 |
| six-head small ResNet, SGD, MGDA-LGN | 321 | 316 | 54 | 307 |
| six-head small ResNet, SGD, SVD-PGA | 393 | 244 | 112 | 249 |
| six-head small ResNet, SGD, OSNMF-PGA | 426 | 211 | 110 | 251 |
| six-head small ResNet, SGD, UPGrad | 367 | 270 | 72 | 289 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.563 [0.548, 0.579] | 0.409 [0.386, 0.432] | 0.736 [0.716, 0.756] | 0.635 [0.614, 0.658] | 0.498 [0.476, 0.520] |
| six-head small ResNet, SGD, MGDA | 0.592 [0.575, 0.611] | 0.535 [0.510, 0.558] | 0.656 [0.628, 0.685] | 0.637 [0.615, 0.660] | 0.582 [0.562, 0.602] |
| six-head small ResNet, SGD, MGDA-LN | 0.580 [0.561, 0.598] | 0.422 [0.394, 0.447] | 0.759 [0.733, 0.781] | 0.663 [0.637, 0.689] | 0.515 [0.490, 0.540] |
| six-head small ResNet, SGD, MGDA-LGN | 0.531 [0.508, 0.552] | 0.227 [0.192, 0.260] | 0.872 [0.844, 0.901] | 0.667 [0.608, 0.727] | 0.339 [0.295, 0.380] |
| six-head small ResNet, SGD, SVD-PGA | 0.560 [0.543, 0.579] | 0.437 [0.412, 0.462] | 0.699 [0.673, 0.724] | 0.620 [0.598, 0.644] | 0.513 [0.490, 0.536] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.575, 0.608] | 0.485 [0.462, 0.510] | 0.710 [0.685, 0.733] | 0.653 [0.632, 0.676] | 0.557 [0.536, 0.579] |
| six-head small ResNet, SGD, UPGrad | 0.567 [0.549, 0.584] | 0.343 [0.318, 0.366] | 0.818 [0.795, 0.841] | 0.680 [0.649, 0.712] | 0.456 [0.431, 0.482] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 162 | 234 | 93 | 259 |
| six-head small ResNet, SGD, MGDA | 212 | 184 | 121 | 231 |
| six-head small ResNet, SGD, MGDA-LN | 167 | 229 | 85 | 267 |
| six-head small ResNet, SGD, MGDA-LGN | 90 | 306 | 45 | 307 |
| six-head small ResNet, SGD, SVD-PGA | 173 | 223 | 106 | 246 |
| six-head small ResNet, SGD, OSNMF-PGA | 192 | 204 | 102 | 250 |
| six-head small ResNet, SGD, UPGrad | 136 | 260 | 64 | 288 |
