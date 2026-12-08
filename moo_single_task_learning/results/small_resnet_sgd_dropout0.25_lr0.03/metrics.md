# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.897 [0.885, 0.909] |
| six-head small ResNet, SGD, MGDA | 0.850 [0.832, 0.867] |
| six-head small ResNet, SGD, MGDA-GN | 0.842 [0.828, 0.856] |
| six-head small ResNet, SGD, MGDA-LN | 0.839 [0.823, 0.855] |
| six-head small ResNet, SGD, MGDA-LGN | 0.887 [0.872, 0.902] |
| six-head small ResNet, SGD, SVD-PGA | 0.751 [0.734, 0.766] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.817 [0.802, 0.832] |
| six-head small ResNet, SGD, UPGrad | 0.884 [0.869, 0.899] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.940 | 0.983 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.872 | 0.829 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.988 | 0.957 |
| six-head small ResNet, SGD, LS | Vidal | 0.788 | 0.821 |
| six-head small ResNet, SGD, MGDA | Baco | 0.919 | 0.970 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.696 | 0.874 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.960 | 0.920 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.824 | 0.680 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.940 | 1.000 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.964 | 0.681 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.876 | 0.909 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.588 | 0.865 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.875 | 0.844 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.728 | 0.953 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.960 | 0.964 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.792 | 0.658 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.899 | 0.957 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.876 | 0.846 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.968 | 0.924 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.804 | 0.824 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.827 | 0.976 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.660 | 0.767 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.792 | 0.789 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.724 | 0.562 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.931 | 0.991 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.852 | 0.672 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.940 | 0.897 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.544 | 0.731 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.960 | 0.905 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.788 | 0.966 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.924 | 0.955 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.864 | 0.747 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 233 | 0 | 3 | 12 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 218 | 4 | 28 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, SGD, LS | Vidal | 4 | 45 | 4 | 197 |
| six-head small ResNet, SGD, MGDA | Baco | 228 | 0 | 3 | 17 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 174 | 4 | 72 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 2 | 240 | 8 |
| six-head small ResNet, SGD, MGDA | Vidal | 7 | 23 | 14 | 206 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 233 | 0 | 3 | 12 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 241 | 3 | 6 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 26 | 219 | 5 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0 | 87 | 16 | 147 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 217 | 0 | 0 | 31 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 182 | 3 | 65 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 3 | 240 | 7 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 40 | 6 | 6 | 198 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 223 | 0 | 12 | 13 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 219 | 5 | 26 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 4 | 242 | 4 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 10 | 36 | 3 | 201 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 205 | 1 | 28 | 14 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 165 | 10 | 75 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 0 | 198 | 52 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 5 | 49 | 15 | 181 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 231 | 0 | 12 | 5 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 213 | 2 | 35 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 1 | 4 | 235 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 100 | 13 | 136 |
| six-head small ResNet, SGD, UPGrad | Baco | 238 | 0 | 6 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 197 | 3 | 50 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 231 | 19 |
| six-head small ResNet, SGD, UPGrad | Vidal | 25 | 7 | 2 | 216 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.592 [0.579, 0.606] | 0.655 [0.631, 0.678] | 0.560 [0.546, 0.574] | 0.435 [0.422, 0.448] | 0.523 [0.506, 0.537] |
| six-head small ResNet, SGD, MGDA | 0.648 [0.636, 0.660] | 0.616 [0.596, 0.635] | 0.665 [0.651, 0.680] | 0.488 [0.474, 0.502] | 0.544 [0.529, 0.558] |
| six-head small ResNet, SGD, MGDA-GN | 0.654 [0.638, 0.670] | 0.800 [0.773, 0.827] | 0.578 [0.558, 0.598] | 0.495 [0.481, 0.510] | 0.612 [0.594, 0.629] |
| six-head small ResNet, SGD, MGDA-LN | 0.582 [0.561, 0.600] | 0.706 [0.678, 0.733] | 0.517 [0.491, 0.542] | 0.431 [0.414, 0.447] | 0.535 [0.516, 0.553] |
| six-head small ResNet, SGD, MGDA-LGN | 0.567 [0.548, 0.586] | 0.600 [0.565, 0.635] | 0.550 [0.529, 0.572] | 0.408 [0.389, 0.427] | 0.486 [0.461, 0.508] |
| six-head small ResNet, SGD, SVD-PGA | 0.631 [0.615, 0.646] | 0.533 [0.506, 0.557] | 0.682 [0.663, 0.700] | 0.464 [0.445, 0.483] | 0.496 [0.476, 0.516] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.622 [0.611, 0.632] | 0.710 [0.690, 0.725] | 0.576 [0.564, 0.590] | 0.464 [0.454, 0.474] | 0.561 [0.549, 0.571] |
| six-head small ResNet, SGD, UPGrad | 0.607 [0.596, 0.618] | 0.671 [0.655, 0.682] | 0.574 [0.560, 0.588] | 0.449 [0.439, 0.459] | 0.538 [0.527, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 167 | 88 | 217 | 276 |
| six-head small ResNet, SGD, MGDA | 157 | 98 | 165 | 328 |
| six-head small ResNet, SGD, MGDA-GN | 204 | 51 | 208 | 285 |
| six-head small ResNet, SGD, MGDA-LN | 180 | 75 | 238 | 255 |
| six-head small ResNet, SGD, MGDA-LGN | 153 | 102 | 222 | 271 |
| six-head small ResNet, SGD, SVD-PGA | 136 | 119 | 157 | 336 |
| six-head small ResNet, SGD, OSNMF-PGA | 181 | 74 | 209 | 284 |
| six-head small ResNet, SGD, UPGrad | 171 | 84 | 210 | 283 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.656 [0.642, 0.670] | 0.652 [0.629, 0.676] | 0.658 [0.640, 0.675] | 0.397 [0.382, 0.412] | 0.493 [0.477, 0.510] |
| six-head small ResNet, SGD, MGDA | 0.697 [0.684, 0.709] | 0.613 [0.590, 0.633] | 0.726 [0.712, 0.741] | 0.436 [0.420, 0.452] | 0.510 [0.493, 0.525] |
| six-head small ResNet, SGD, MGDA-GN | 0.678 [0.663, 0.691] | 0.797 [0.766, 0.820] | 0.637 [0.621, 0.654] | 0.431 [0.417, 0.445] | 0.560 [0.541, 0.575] |
| six-head small ResNet, SGD, MGDA-LN | 0.683 [0.668, 0.698] | 0.703 [0.676, 0.730] | 0.677 [0.659, 0.694] | 0.429 [0.412, 0.446] | 0.533 [0.513, 0.551] |
| six-head small ResNet, SGD, MGDA-LGN | 0.651 [0.635, 0.667] | 0.598 [0.562, 0.633] | 0.670 [0.651, 0.687] | 0.384 [0.365, 0.404] | 0.468 [0.445, 0.491] |
| six-head small ResNet, SGD, SVD-PGA | 0.720 [0.708, 0.732] | 0.531 [0.504, 0.555] | 0.786 [0.772, 0.799] | 0.461 [0.441, 0.481] | 0.494 [0.473, 0.513] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.713 [0.704, 0.721] | 0.707 [0.688, 0.723] | 0.716 [0.706, 0.725] | 0.462 [0.451, 0.472] | 0.559 [0.547, 0.569] |
| six-head small ResNet, SGD, UPGrad | 0.598 [0.585, 0.611] | 0.668 [0.652, 0.680] | 0.574 [0.558, 0.592] | 0.351 [0.342, 0.361] | 0.460 [0.450, 0.471] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 167 | 89 | 254 | 488 |
| six-head small ResNet, SGD, MGDA | 157 | 99 | 203 | 539 |
| six-head small ResNet, SGD, MGDA-GN | 204 | 52 | 269 | 473 |
| six-head small ResNet, SGD, MGDA-LN | 180 | 76 | 240 | 502 |
| six-head small ResNet, SGD, MGDA-LGN | 153 | 103 | 245 | 497 |
| six-head small ResNet, SGD, SVD-PGA | 136 | 120 | 159 | 583 |
| six-head small ResNet, SGD, OSNMF-PGA | 181 | 75 | 211 | 531 |
| six-head small ResNet, SGD, UPGrad | 171 | 85 | 316 | 426 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.643 [0.626, 0.661] | 0.615 [0.592, 0.639] | 0.693 [0.670, 0.715] | 0.779 [0.766, 0.794] | 0.688 [0.670, 0.706] |
| six-head small ResNet, SGD, MGDA | 0.666 [0.654, 0.677] | 0.692 [0.678, 0.706] | 0.620 [0.598, 0.640] | 0.763 [0.753, 0.773] | 0.726 [0.715, 0.736] |
| six-head small ResNet, SGD, MGDA-GN | 0.673 [0.659, 0.686] | 0.636 [0.617, 0.653] | 0.740 [0.717, 0.762] | 0.812 [0.798, 0.825] | 0.713 [0.699, 0.726] |
| six-head small ResNet, SGD, MGDA-LN | 0.662 [0.647, 0.677] | 0.661 [0.642, 0.680] | 0.665 [0.643, 0.687] | 0.777 [0.763, 0.790] | 0.714 [0.700, 0.729] |
| six-head small ResNet, SGD, MGDA-LGN | 0.639 [0.623, 0.655] | 0.565 [0.543, 0.587] | 0.770 [0.745, 0.798] | 0.813 [0.795, 0.831] | 0.667 [0.649, 0.684] |
| six-head small ResNet, SGD, SVD-PGA | 0.683 [0.668, 0.697] | 0.666 [0.648, 0.681] | 0.715 [0.687, 0.742] | 0.805 [0.788, 0.821] | 0.729 [0.715, 0.741] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.676 [0.661, 0.691] | 0.648 [0.633, 0.666] | 0.726 [0.698, 0.753] | 0.807 [0.790, 0.824] | 0.719 [0.705, 0.732] |
| six-head small ResNet, SGD, UPGrad | 0.679 [0.667, 0.692] | 0.617 [0.603, 0.631] | 0.789 [0.767, 0.814] | 0.838 [0.822, 0.854] | 0.711 [0.699, 0.723] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 392 | 245 | 111 | 250 |
| six-head small ResNet, SGD, MGDA | 441 | 196 | 137 | 224 |
| six-head small ResNet, SGD, MGDA-GN | 405 | 232 | 94 | 267 |
| six-head small ResNet, SGD, MGDA-LN | 421 | 216 | 121 | 240 |
| six-head small ResNet, SGD, MGDA-LGN | 360 | 277 | 83 | 278 |
| six-head small ResNet, SGD, SVD-PGA | 424 | 213 | 103 | 258 |
| six-head small ResNet, SGD, OSNMF-PGA | 413 | 224 | 99 | 262 |
| six-head small ResNet, SGD, UPGrad | 393 | 244 | 76 | 285 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.553 [0.533, 0.574] | 0.414 [0.384, 0.447] | 0.710 [0.688, 0.733] | 0.617 [0.589, 0.643] | 0.495 [0.466, 0.525] |
| six-head small ResNet, SGD, MGDA | 0.571 [0.556, 0.586] | 0.513 [0.492, 0.533] | 0.636 [0.616, 0.656] | 0.613 [0.597, 0.629] | 0.558 [0.541, 0.576] |
| six-head small ResNet, SGD, MGDA-GN | 0.579 [0.560, 0.598] | 0.419 [0.391, 0.447] | 0.759 [0.736, 0.781] | 0.661 [0.634, 0.688] | 0.513 [0.485, 0.539] |
| six-head small ResNet, SGD, MGDA-LN | 0.586 [0.570, 0.603] | 0.500 [0.477, 0.523] | 0.682 [0.656, 0.705] | 0.639 [0.619, 0.659] | 0.561 [0.541, 0.581] |
| six-head small ResNet, SGD, MGDA-LGN | 0.548 [0.527, 0.568] | 0.333 [0.303, 0.364] | 0.790 [0.764, 0.815] | 0.641 [0.605, 0.675] | 0.439 [0.407, 0.470] |
| six-head small ResNet, SGD, SVD-PGA | 0.594 [0.575, 0.612] | 0.470 [0.447, 0.495] | 0.733 [0.705, 0.761] | 0.664 [0.637, 0.692] | 0.550 [0.528, 0.572] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.583 [0.563, 0.602] | 0.442 [0.414, 0.467] | 0.741 [0.713, 0.770] | 0.658 [0.630, 0.685] | 0.529 [0.503, 0.552] |
| six-head small ResNet, SGD, UPGrad | 0.586 [0.568, 0.603] | 0.389 [0.366, 0.412] | 0.807 [0.781, 0.830] | 0.694 [0.665, 0.724] | 0.498 [0.475, 0.522] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 164 | 232 | 102 | 250 |
| six-head small ResNet, SGD, MGDA | 203 | 193 | 128 | 224 |
| six-head small ResNet, SGD, MGDA-GN | 166 | 230 | 85 | 267 |
| six-head small ResNet, SGD, MGDA-LN | 198 | 198 | 112 | 240 |
| six-head small ResNet, SGD, MGDA-LGN | 132 | 264 | 74 | 278 |
| six-head small ResNet, SGD, SVD-PGA | 186 | 210 | 94 | 258 |
| six-head small ResNet, SGD, OSNMF-PGA | 175 | 221 | 91 | 261 |
| six-head small ResNet, SGD, UPGrad | 154 | 242 | 68 | 284 |
