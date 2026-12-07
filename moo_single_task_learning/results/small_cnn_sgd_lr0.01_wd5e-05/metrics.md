# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.866 [0.849, 0.881] |
| six-head CNN, SGD, MGDA | 0.848 [0.831, 0.864] |
| six-head CNN, SGD, MGDA-GN | 0.839 [0.822, 0.855] |
| six-head CNN, SGD, MGDA-LN | 0.874 [0.860, 0.888] |
| six-head CNN, SGD, MGDA-LGN | 0.827 [0.812, 0.841] |
| six-head CNN, SGD, SVD-PGA | 0.889 [0.875, 0.903] |
| six-head CNN, SGD, OSNMF-PGA | 0.843 [0.827, 0.859] |
| six-head CNN, SGD, UPGrad | 0.897 [0.885, 0.909] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.915 | 0.966 |
| six-head CNN, SGD, LS | Cab Franc | 0.816 | 0.826 |
| six-head CNN, SGD, LS | Chardonnay | 0.976 | 0.938 |
| six-head CNN, SGD, LS | Vidal | 0.756 | 0.738 |
| six-head CNN, SGD, MGDA | Baco | 0.944 | 0.886 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.776 | 0.851 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.956 | 0.968 |
| six-head CNN, SGD, MGDA | Vidal | 0.716 | 0.691 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.944 | 0.983 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.904 | 0.675 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.792 | 0.966 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.716 | 0.814 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.944 | 0.925 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.780 | 0.859 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.976 | 0.953 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.796 | 0.760 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.976 | 0.938 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.828 | 0.764 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.804 | 0.962 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.700 | 0.673 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.976 | 0.992 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.852 | 0.813 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.948 | 0.963 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.780 | 0.793 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.931 | 0.979 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.760 | 0.812 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.880 | 0.936 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.800 | 0.683 |
| six-head CNN, SGD, UPGrad | Baco | 0.964 | 0.968 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.820 | 0.858 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.980 | 0.972 |
| six-head CNN, SGD, UPGrad | Vidal | 0.824 | 0.792 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 227 | 0 | 5 | 16 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 204 | 1 | 45 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, LS | Vidal | 8 | 43 | 10 | 189 |
| six-head CNN, SGD, MGDA | Baco | 234 | 0 | 0 | 14 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 194 | 1 | 55 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, MGDA | Vidal | 30 | 34 | 7 | 179 |
| six-head CNN, SGD, MGDA-GN | Baco | 234 | 0 | 7 | 7 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 226 | 0 | 24 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 42 | 198 | 10 |
| six-head CNN, SGD, MGDA-GN | Vidal | 4 | 67 | 0 | 179 |
| six-head CNN, SGD, MGDA-LN | Baco | 234 | 0 | 3 | 11 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 2 | 195 | 7 | 46 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, MGDA-LN | Vidal | 17 | 32 | 2 | 199 |
| six-head CNN, SGD, MGDA-LGN | Baco | 242 | 0 | 1 | 5 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 207 | 2 | 41 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 2 | 8 | 201 | 39 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 14 | 56 | 5 | 175 |
| six-head CNN, SGD, SVD-PGA | Baco | 242 | 0 | 2 | 4 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 213 | 3 | 34 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 237 | 13 |
| six-head CNN, SGD, SVD-PGA | Vidal | 2 | 49 | 4 | 195 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 231 | 0 | 1 | 16 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 190 | 11 | 49 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 220 | 28 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 5 | 42 | 3 | 200 |
| six-head CNN, SGD, UPGrad | Baco | 239 | 0 | 2 | 7 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 205 | 3 | 42 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, UPGrad | Vidal | 8 | 34 | 2 | 206 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.644 [0.627, 0.663] | 0.678 [0.643, 0.710] | 0.627 [0.606, 0.649] | 0.485 [0.466, 0.504] | 0.565 [0.543, 0.586] |
| six-head CNN, SGD, MGDA | 0.543 [0.527, 0.557] | 0.718 [0.690, 0.745] | 0.452 [0.434, 0.471] | 0.404 [0.392, 0.416] | 0.517 [0.501, 0.532] |
| six-head CNN, SGD, MGDA-GN | 0.620 [0.604, 0.636] | 0.820 [0.792, 0.847] | 0.517 [0.497, 0.535] | 0.468 [0.454, 0.481] | 0.595 [0.578, 0.613] |
| six-head CNN, SGD, MGDA-LN | 0.590 [0.574, 0.606] | 0.733 [0.710, 0.761] | 0.515 [0.495, 0.534] | 0.439 [0.426, 0.453] | 0.549 [0.534, 0.566] |
| six-head CNN, SGD, MGDA-LGN | 0.592 [0.580, 0.604] | 0.757 [0.733, 0.780] | 0.507 [0.495, 0.519] | 0.443 [0.432, 0.452] | 0.559 [0.544, 0.572] |
| six-head CNN, SGD, SVD-PGA | 0.591 [0.579, 0.602] | 0.675 [0.651, 0.698] | 0.548 [0.535, 0.560] | 0.435 [0.425, 0.446] | 0.529 [0.515, 0.543] |
| six-head CNN, SGD, OSNMF-PGA | 0.608 [0.595, 0.620] | 0.773 [0.745, 0.804] | 0.523 [0.509, 0.538] | 0.456 [0.444, 0.467] | 0.574 [0.557, 0.589] |
| six-head CNN, SGD, UPGrad | 0.584 [0.570, 0.598] | 0.741 [0.718, 0.761] | 0.503 [0.485, 0.521] | 0.435 [0.424, 0.447] | 0.549 [0.535, 0.562] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 173 | 82 | 184 | 309 |
| six-head CNN, SGD, MGDA | 183 | 72 | 270 | 223 |
| six-head CNN, SGD, MGDA-GN | 209 | 46 | 238 | 255 |
| six-head CNN, SGD, MGDA-LN | 187 | 68 | 239 | 254 |
| six-head CNN, SGD, MGDA-LGN | 193 | 62 | 243 | 250 |
| six-head CNN, SGD, SVD-PGA | 172 | 83 | 223 | 270 |
| six-head CNN, SGD, OSNMF-PGA | 197 | 58 | 235 | 258 |
| six-head CNN, SGD, UPGrad | 189 | 66 | 245 | 248 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.730 [0.716, 0.744] | 0.676 [0.644, 0.711] | 0.749 [0.736, 0.764] | 0.482 [0.463, 0.501] | 0.563 [0.541, 0.584] |
| six-head CNN, SGD, MGDA | 0.599 [0.586, 0.612] | 0.715 [0.688, 0.742] | 0.559 [0.544, 0.573] | 0.359 [0.347, 0.370] | 0.478 [0.462, 0.493] |
| six-head CNN, SGD, MGDA-GN | 0.713 [0.701, 0.725] | 0.816 [0.789, 0.844] | 0.678 [0.666, 0.690] | 0.467 [0.454, 0.480] | 0.594 [0.576, 0.611] |
| six-head CNN, SGD, MGDA-LN | 0.674 [0.660, 0.688] | 0.730 [0.703, 0.758] | 0.655 [0.639, 0.670] | 0.422 [0.408, 0.437] | 0.535 [0.519, 0.552] |
| six-head CNN, SGD, MGDA-LGN | 0.666 [0.653, 0.678] | 0.754 [0.727, 0.777] | 0.636 [0.621, 0.651] | 0.417 [0.404, 0.429] | 0.537 [0.522, 0.552] |
| six-head CNN, SGD, SVD-PGA | 0.685 [0.676, 0.694] | 0.672 [0.652, 0.691] | 0.690 [0.679, 0.701] | 0.428 [0.416, 0.439] | 0.523 [0.509, 0.536] |
| six-head CNN, SGD, OSNMF-PGA | 0.701 [0.691, 0.712] | 0.770 [0.742, 0.797] | 0.678 [0.667, 0.689] | 0.452 [0.440, 0.464] | 0.569 [0.553, 0.585] |
| six-head CNN, SGD, UPGrad | 0.680 [0.668, 0.692] | 0.738 [0.715, 0.758] | 0.660 [0.647, 0.674] | 0.429 [0.416, 0.441] | 0.542 [0.528, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 173 | 83 | 186 | 556 |
| six-head CNN, SGD, MGDA | 183 | 73 | 327 | 415 |
| six-head CNN, SGD, MGDA-GN | 209 | 47 | 239 | 503 |
| six-head CNN, SGD, MGDA-LN | 187 | 69 | 256 | 486 |
| six-head CNN, SGD, MGDA-LGN | 193 | 63 | 270 | 472 |
| six-head CNN, SGD, SVD-PGA | 172 | 84 | 230 | 512 |
| six-head CNN, SGD, OSNMF-PGA | 197 | 59 | 239 | 503 |
| six-head CNN, SGD, UPGrad | 189 | 67 | 252 | 490 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.671 [0.658, 0.683] | 0.662 [0.647, 0.678] | 0.687 [0.665, 0.712] | 0.789 [0.776, 0.802] | 0.720 [0.708, 0.732] |
| six-head CNN, SGD, MGDA | 0.667 [0.654, 0.680] | 0.626 [0.611, 0.642] | 0.740 [0.715, 0.765] | 0.809 [0.795, 0.824] | 0.706 [0.693, 0.718] |
| six-head CNN, SGD, MGDA-GN | 0.667 [0.655, 0.680] | 0.620 [0.606, 0.636] | 0.751 [0.729, 0.773] | 0.814 [0.800, 0.829] | 0.704 [0.692, 0.717] |
| six-head CNN, SGD, MGDA-LN | 0.650 [0.636, 0.664] | 0.600 [0.579, 0.619] | 0.740 [0.723, 0.759] | 0.803 [0.790, 0.815] | 0.686 [0.671, 0.701] |
| six-head CNN, SGD, MGDA-LGN | 0.680 [0.665, 0.695] | 0.675 [0.658, 0.694] | 0.690 [0.665, 0.715] | 0.793 [0.779, 0.808] | 0.729 [0.716, 0.743] |
| six-head CNN, SGD, SVD-PGA | 0.687 [0.676, 0.698] | 0.677 [0.664, 0.689] | 0.706 [0.687, 0.726] | 0.803 [0.792, 0.814] | 0.734 [0.724, 0.745] |
| six-head CNN, SGD, OSNMF-PGA | 0.678 [0.668, 0.689] | 0.653 [0.641, 0.666] | 0.723 [0.704, 0.742] | 0.806 [0.795, 0.817] | 0.722 [0.712, 0.731] |
| six-head CNN, SGD, UPGrad | 0.680 [0.668, 0.691] | 0.630 [0.615, 0.644] | 0.770 [0.753, 0.787] | 0.829 [0.817, 0.840] | 0.715 [0.704, 0.727] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 422 | 215 | 113 | 248 |
| six-head CNN, SGD, MGDA | 399 | 238 | 94 | 267 |
| six-head CNN, SGD, MGDA-GN | 395 | 242 | 90 | 271 |
| six-head CNN, SGD, MGDA-LN | 382 | 255 | 94 | 267 |
| six-head CNN, SGD, MGDA-LGN | 430 | 207 | 112 | 249 |
| six-head CNN, SGD, SVD-PGA | 431 | 206 | 106 | 255 |
| six-head CNN, SGD, OSNMF-PGA | 416 | 221 | 100 | 261 |
| six-head CNN, SGD, UPGrad | 401 | 236 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.579 [0.561, 0.596] | 0.470 [0.444, 0.492] | 0.702 [0.676, 0.724] | 0.639 [0.617, 0.661] | 0.541 [0.519, 0.563] |
| six-head CNN, SGD, MGDA | 0.572 [0.556, 0.588] | 0.407 [0.384, 0.429] | 0.759 [0.733, 0.781] | 0.654 [0.628, 0.680] | 0.502 [0.478, 0.523] |
| six-head CNN, SGD, MGDA-GN | 0.568 [0.552, 0.586] | 0.389 [0.366, 0.412] | 0.770 [0.747, 0.793] | 0.655 [0.628, 0.682] | 0.488 [0.465, 0.511] |
| six-head CNN, SGD, MGDA-LN | 0.560 [0.544, 0.578] | 0.384 [0.356, 0.409] | 0.759 [0.739, 0.778] | 0.641 [0.616, 0.667] | 0.480 [0.453, 0.505] |
| six-head CNN, SGD, MGDA-LGN | 0.588 [0.568, 0.607] | 0.485 [0.457, 0.513] | 0.705 [0.679, 0.730] | 0.649 [0.624, 0.672] | 0.555 [0.530, 0.578] |
| six-head CNN, SGD, SVD-PGA | 0.596 [0.582, 0.611] | 0.482 [0.462, 0.503] | 0.724 [0.705, 0.744] | 0.663 [0.644, 0.683] | 0.558 [0.540, 0.577] |
| six-head CNN, SGD, OSNMF-PGA | 0.586 [0.572, 0.599] | 0.449 [0.432, 0.467] | 0.739 [0.719, 0.759] | 0.659 [0.640, 0.679] | 0.535 [0.518, 0.551] |
| six-head CNN, SGD, UPGrad | 0.588 [0.574, 0.603] | 0.409 [0.386, 0.432] | 0.790 [0.773, 0.807] | 0.686 [0.664, 0.708] | 0.513 [0.490, 0.534] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 186 | 210 | 105 | 247 |
| six-head CNN, SGD, MGDA | 161 | 235 | 85 | 267 |
| six-head CNN, SGD, MGDA-GN | 154 | 242 | 81 | 271 |
| six-head CNN, SGD, MGDA-LN | 152 | 244 | 85 | 267 |
| six-head CNN, SGD, MGDA-LGN | 192 | 204 | 104 | 248 |
| six-head CNN, SGD, SVD-PGA | 191 | 205 | 97 | 255 |
| six-head CNN, SGD, OSNMF-PGA | 178 | 218 | 92 | 260 |
| six-head CNN, SGD, UPGrad | 162 | 234 | 74 | 278 |
