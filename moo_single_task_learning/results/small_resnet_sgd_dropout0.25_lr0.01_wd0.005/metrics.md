# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.901 [0.889, 0.913] |
| six-head small ResNet, SGD, MGDA | 0.869 [0.854, 0.883] |
| six-head small ResNet, SGD, MGDA-LN | 0.827 [0.811, 0.842] |
| six-head small ResNet, SGD, MGDA-LGN | 0.890 [0.875, 0.904] |
| six-head small ResNet, SGD, SVD-PGA | 0.896 [0.882, 0.909] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.888 [0.874, 0.901] |
| six-head small ResNet, SGD, UPGrad | 0.899 [0.886, 0.911] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.960 | 0.937 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.848 | 0.938 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.992 | 0.844 |
| six-head small ResNet, SGD, LS | Vidal | 0.804 | 0.897 |
| six-head small ResNet, SGD, MGDA | Baco | 1.000 | 0.976 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.752 | 0.787 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.948 | 0.983 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.776 | 0.735 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.944 | 0.890 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.676 | 0.837 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.932 | 0.889 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.756 | 0.697 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.944 | 0.967 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.864 | 0.809 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.984 | 0.935 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.768 | 0.850 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.988 | 0.996 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.856 | 0.801 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.956 | 0.964 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.784 | 0.827 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.899 | 0.982 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.900 | 0.809 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.964 | 0.934 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.838 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.980 | 0.938 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.876 | 0.849 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.956 | 0.988 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.784 | 0.820 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 238 | 0 | 9 | 1 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 212 | 18 | 20 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 0 | 248 | 2 |
| six-head small ResNet, SGD, LS | Vidal | 16 | 14 | 19 | 201 |
| six-head small ResNet, SGD, MGDA | Baco | 248 | 0 | 0 | 0 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 188 | 4 | 58 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 1 | 237 | 12 |
| six-head small ResNet, SGD, MGDA | Vidal | 6 | 50 | 0 | 194 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 234 | 0 | 2 | 12 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 7 | 169 | 21 | 53 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 0 | 233 | 17 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 22 | 33 | 6 | 189 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 234 | 0 | 11 | 3 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 216 | 6 | 28 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 1 | 0 | 246 | 3 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 7 | 51 | 0 | 192 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 245 | 0 | 1 | 2 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 214 | 7 | 29 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 239 | 10 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 1 | 52 | 1 | 196 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 223 | 0 | 14 | 11 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 2 | 225 | 3 | 20 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 241 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 2 | 51 | 0 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 243 | 0 | 1 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 219 | 1 | 30 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 2 | 239 | 9 |
| six-head small ResNet, SGD, UPGrad | Vidal | 16 | 37 | 1 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.636 [0.623, 0.650] | 0.596 [0.569, 0.620] | 0.657 [0.643, 0.673] | 0.474 [0.458, 0.489] | 0.528 [0.509, 0.545] |
| six-head small ResNet, SGD, MGDA | 0.600 [0.586, 0.615] | 0.627 [0.604, 0.651] | 0.586 [0.566, 0.606] | 0.440 [0.425, 0.454] | 0.517 [0.500, 0.532] |
| six-head small ResNet, SGD, MGDA-LN | 0.586 [0.574, 0.599] | 0.624 [0.604, 0.643] | 0.566 [0.550, 0.582] | 0.426 [0.414, 0.439] | 0.506 [0.492, 0.519] |
| six-head small ResNet, SGD, MGDA-LGN | 0.619 [0.599, 0.639] | 0.647 [0.616, 0.678] | 0.604 [0.578, 0.629] | 0.458 [0.439, 0.478] | 0.537 [0.516, 0.558] |
| six-head small ResNet, SGD, SVD-PGA | 0.596 [0.580, 0.612] | 0.753 [0.729, 0.776] | 0.515 [0.495, 0.535] | 0.445 [0.433, 0.459] | 0.560 [0.545, 0.575] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.596 [0.576, 0.618] | 0.706 [0.675, 0.741] | 0.540 [0.513, 0.566] | 0.442 [0.424, 0.462] | 0.544 [0.522, 0.566] |
| six-head small ResNet, SGD, UPGrad | 0.627 [0.611, 0.643] | 0.765 [0.737, 0.788] | 0.556 [0.533, 0.578] | 0.471 [0.456, 0.486] | 0.583 [0.566, 0.599] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 152 | 103 | 169 | 324 |
| six-head small ResNet, SGD, MGDA | 160 | 95 | 204 | 289 |
| six-head small ResNet, SGD, MGDA-LN | 159 | 96 | 214 | 279 |
| six-head small ResNet, SGD, MGDA-LGN | 165 | 90 | 195 | 298 |
| six-head small ResNet, SGD, SVD-PGA | 192 | 63 | 239 | 254 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 75 | 227 | 266 |
| six-head small ResNet, SGD, UPGrad | 195 | 60 | 219 | 274 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.673 [0.657, 0.689] | 0.594 [0.566, 0.617] | 0.701 [0.682, 0.720] | 0.406 [0.388, 0.425] | 0.483 [0.463, 0.502] |
| six-head small ResNet, SGD, MGDA | 0.680 [0.667, 0.693] | 0.625 [0.602, 0.645] | 0.699 [0.683, 0.716] | 0.418 [0.402, 0.434] | 0.501 [0.483, 0.517] |
| six-head small ResNet, SGD, MGDA-LN | 0.683 [0.672, 0.693] | 0.621 [0.598, 0.637] | 0.705 [0.693, 0.717] | 0.421 [0.408, 0.433] | 0.502 [0.487, 0.515] |
| six-head small ResNet, SGD, MGDA-LGN | 0.648 [0.629, 0.667] | 0.645 [0.613, 0.676] | 0.650 [0.628, 0.671] | 0.388 [0.370, 0.408] | 0.485 [0.464, 0.507] |
| six-head small ResNet, SGD, SVD-PGA | 0.693 [0.681, 0.705] | 0.750 [0.727, 0.773] | 0.674 [0.659, 0.687] | 0.442 [0.429, 0.456] | 0.557 [0.540, 0.573] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.693 [0.676, 0.709] | 0.703 [0.668, 0.734] | 0.690 [0.673, 0.708] | 0.439 [0.420, 0.458] | 0.541 [0.518, 0.563] |
| six-head small ResNet, SGD, UPGrad | 0.701 [0.686, 0.715] | 0.762 [0.734, 0.789] | 0.681 [0.663, 0.697] | 0.451 [0.435, 0.467] | 0.567 [0.549, 0.584] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 152 | 104 | 222 | 520 |
| six-head small ResNet, SGD, MGDA | 160 | 96 | 223 | 519 |
| six-head small ResNet, SGD, MGDA-LN | 159 | 97 | 219 | 523 |
| six-head small ResNet, SGD, MGDA-LGN | 165 | 91 | 260 | 482 |
| six-head small ResNet, SGD, SVD-PGA | 192 | 64 | 242 | 500 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 76 | 230 | 512 |
| six-head small ResNet, SGD, UPGrad | 195 | 61 | 237 | 505 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.678 [0.664, 0.692] | 0.714 [0.699, 0.730] | 0.615 [0.590, 0.640] | 0.766 [0.754, 0.779] | 0.739 [0.727, 0.751] |
| six-head small ResNet, SGD, MGDA | 0.663 [0.651, 0.675] | 0.619 [0.603, 0.634] | 0.742 [0.726, 0.762] | 0.809 [0.798, 0.820] | 0.701 [0.689, 0.713] |
| six-head small ResNet, SGD, MGDA-LN | 0.667 [0.650, 0.683] | 0.617 [0.598, 0.636] | 0.756 [0.729, 0.784] | 0.817 [0.799, 0.835] | 0.703 [0.687, 0.718] |
| six-head small ResNet, SGD, MGDA-LGN | 0.657 [0.646, 0.669] | 0.620 [0.604, 0.636] | 0.723 [0.706, 0.740] | 0.798 [0.788, 0.808] | 0.698 [0.686, 0.710] |
| six-head small ResNet, SGD, SVD-PGA | 0.671 [0.658, 0.683] | 0.626 [0.611, 0.642] | 0.751 [0.729, 0.770] | 0.816 [0.802, 0.829] | 0.709 [0.696, 0.721] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.676 [0.663, 0.688] | 0.656 [0.642, 0.670] | 0.712 [0.687, 0.734] | 0.801 [0.787, 0.814] | 0.721 [0.709, 0.732] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.653, 0.682] | 0.650 [0.631, 0.669] | 0.701 [0.676, 0.723] | 0.793 [0.779, 0.807] | 0.714 [0.700, 0.728] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 455 | 182 | 139 | 222 |
| six-head small ResNet, SGD, MGDA | 394 | 243 | 93 | 268 |
| six-head small ResNet, SGD, MGDA-LN | 393 | 244 | 88 | 273 |
| six-head small ResNet, SGD, MGDA-LGN | 395 | 242 | 100 | 261 |
| six-head small ResNet, SGD, SVD-PGA | 399 | 238 | 90 | 271 |
| six-head small ResNet, SGD, OSNMF-PGA | 418 | 219 | 104 | 257 |
| six-head small ResNet, SGD, UPGrad | 414 | 223 | 108 | 253 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.588 [0.571, 0.606] | 0.551 [0.525, 0.576] | 0.631 [0.605, 0.656] | 0.626 [0.608, 0.646] | 0.586 [0.567, 0.605] |
| six-head small ResNet, SGD, MGDA | 0.566 [0.549, 0.580] | 0.391 [0.366, 0.414] | 0.761 [0.741, 0.778] | 0.649 [0.625, 0.671] | 0.488 [0.463, 0.511] |
| six-head small ResNet, SGD, MGDA-LN | 0.575 [0.555, 0.595] | 0.404 [0.374, 0.432] | 0.767 [0.739, 0.793] | 0.661 [0.629, 0.693] | 0.502 [0.473, 0.530] |
| six-head small ResNet, SGD, MGDA-LGN | 0.564 [0.549, 0.579] | 0.409 [0.386, 0.434] | 0.739 [0.722, 0.756] | 0.638 [0.618, 0.656] | 0.498 [0.476, 0.520] |
| six-head small ResNet, SGD, SVD-PGA | 0.575 [0.559, 0.592] | 0.402 [0.376, 0.429] | 0.770 [0.747, 0.790] | 0.662 [0.637, 0.688] | 0.500 [0.475, 0.525] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.580 [0.563, 0.598] | 0.447 [0.424, 0.470] | 0.730 [0.705, 0.756] | 0.651 [0.627, 0.676] | 0.530 [0.508, 0.551] |
| six-head small ResNet, SGD, UPGrad | 0.572 [0.553, 0.591] | 0.442 [0.414, 0.470] | 0.719 [0.696, 0.744] | 0.639 [0.615, 0.663] | 0.522 [0.498, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 218 | 178 | 130 | 222 |
| six-head small ResNet, SGD, MGDA | 155 | 241 | 84 | 268 |
| six-head small ResNet, SGD, MGDA-LN | 160 | 236 | 82 | 270 |
| six-head small ResNet, SGD, MGDA-LGN | 162 | 234 | 92 | 260 |
| six-head small ResNet, SGD, SVD-PGA | 159 | 237 | 81 | 271 |
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 219 | 95 | 257 |
| six-head small ResNet, SGD, UPGrad | 175 | 221 | 99 | 253 |
