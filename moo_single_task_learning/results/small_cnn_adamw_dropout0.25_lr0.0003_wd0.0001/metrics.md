# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.898 [0.885, 0.910] |
| six-head CNN, AdamW, MGDA | 0.855 [0.840, 0.870] |
| six-head CNN, AdamW, MGDA-GN | 0.858 [0.845, 0.870] |
| six-head CNN, AdamW, MGDA-LN | 0.874 [0.857, 0.890] |
| six-head CNN, AdamW, MGDA-LGN | 0.861 [0.844, 0.877] |
| six-head CNN, AdamW, SVD-PGA | 0.867 [0.857, 0.877] |
| six-head CNN, AdamW, OSNMF-PGA | 0.872 [0.859, 0.886] |
| six-head CNN, AdamW, UPGrad | 0.857 [0.843, 0.872] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.940 | 0.936 |
| six-head CNN, AdamW, LS | Cab Franc | 0.892 | 0.861 |
| six-head CNN, AdamW, LS | Chardonnay | 0.968 | 0.945 |
| six-head CNN, AdamW, LS | Vidal | 0.792 | 0.846 |
| six-head CNN, AdamW, MGDA | Baco | 0.907 | 0.987 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.852 | 0.761 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.868 | 0.935 |
| six-head CNN, AdamW, MGDA | Vidal | 0.792 | 0.767 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.948 | 0.861 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.712 | 0.886 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.980 | 0.942 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.792 | 0.750 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.907 | 0.896 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.800 | 0.905 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.972 | 0.927 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.816 | 0.773 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.871 | 0.952 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.816 | 0.813 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.976 | 0.884 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.780 | 0.799 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.903 | 0.974 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.988 | 0.710 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.788 | 0.925 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.788 | 0.952 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.944 | 0.925 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.716 | 0.877 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.968 | 0.931 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.860 | 0.765 |
| six-head CNN, AdamW, UPGrad | Baco | 0.972 | 0.980 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.836 | 0.780 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.884 | 0.961 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.736 | 0.724 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 233 | 0 | 12 | 3 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 223 | 0 | 27 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 2 | 242 | 6 |
| six-head CNN, AdamW, LS | Vidal | 16 | 34 | 2 | 198 |
| six-head CNN, AdamW, MGDA | Baco | 225 | 0 | 15 | 8 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0 | 213 | 0 | 37 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 18 | 217 | 15 |
| six-head CNN, AdamW, MGDA | Vidal | 3 | 49 | 0 | 198 |
| six-head CNN, AdamW, MGDA-GN | Baco | 235 | 0 | 5 | 8 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 8 | 178 | 9 | 55 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 2 | 245 | 3 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 30 | 21 | 1 | 198 |
| six-head CNN, AdamW, MGDA-LN | Baco | 225 | 0 | 14 | 9 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 1 | 200 | 2 | 47 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 3 | 243 | 4 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 25 | 18 | 3 | 204 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 216 | 1 | 19 | 12 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 3 | 204 | 8 | 35 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 4 | 244 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 8 | 42 | 5 | 195 |
| six-head CNN, AdamW, SVD-PGA | Baco | 224 | 5 | 15 | 4 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0 | 247 | 0 | 3 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 50 | 197 | 3 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 6 | 46 | 1 | 197 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 234 | 6 | 7 | 1 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0 | 179 | 10 | 61 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 4 | 242 | 4 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 19 | 15 | 1 | 215 |
| six-head CNN, AdamW, UPGrad | Baco | 241 | 0 | 5 | 2 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 209 | 1 | 40 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 1 | 221 | 28 |
| six-head CNN, AdamW, UPGrad | Vidal | 5 | 58 | 3 | 184 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.575 [0.561, 0.590] | 0.678 [0.655, 0.698] | 0.521 [0.503, 0.540] | 0.423 [0.411, 0.435] | 0.521 [0.507, 0.536] |
| six-head CNN, AdamW, MGDA | 0.551 [0.539, 0.563] | 0.722 [0.698, 0.745] | 0.462 [0.448, 0.477] | 0.410 [0.400, 0.419] | 0.523 [0.510, 0.536] |
| six-head CNN, AdamW, MGDA-GN | 0.592 [0.574, 0.610] | 0.643 [0.608, 0.675] | 0.566 [0.546, 0.586] | 0.434 [0.416, 0.452] | 0.518 [0.496, 0.539] |
| six-head CNN, AdamW, MGDA-LN | 0.590 [0.572, 0.607] | 0.812 [0.780, 0.843] | 0.475 [0.454, 0.497] | 0.444 [0.430, 0.458] | 0.574 [0.556, 0.592] |
| six-head CNN, AdamW, MGDA-LGN | 0.552 [0.536, 0.568] | 0.682 [0.651, 0.714] | 0.485 [0.467, 0.503] | 0.407 [0.393, 0.420] | 0.510 [0.491, 0.527] |
| six-head CNN, AdamW, SVD-PGA | 0.583 [0.566, 0.600] | 0.710 [0.678, 0.741] | 0.517 [0.495, 0.540] | 0.432 [0.416, 0.447] | 0.537 [0.518, 0.556] |
| six-head CNN, AdamW, OSNMF-PGA | 0.591 [0.572, 0.610] | 0.612 [0.584, 0.639] | 0.580 [0.556, 0.604] | 0.430 [0.412, 0.448] | 0.505 [0.485, 0.525] |
| six-head CNN, AdamW, UPGrad | 0.591 [0.579, 0.603] | 0.749 [0.725, 0.776] | 0.509 [0.497, 0.521] | 0.441 [0.431, 0.452] | 0.555 [0.540, 0.570] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 173 | 82 | 236 | 257 |
| six-head CNN, AdamW, MGDA | 184 | 71 | 265 | 228 |
| six-head CNN, AdamW, MGDA-GN | 164 | 91 | 214 | 279 |
| six-head CNN, AdamW, MGDA-LN | 207 | 48 | 259 | 234 |
| six-head CNN, AdamW, MGDA-LGN | 174 | 81 | 254 | 239 |
| six-head CNN, AdamW, SVD-PGA | 181 | 74 | 238 | 255 |
| six-head CNN, AdamW, OSNMF-PGA | 156 | 99 | 207 | 286 |
| six-head CNN, AdamW, UPGrad | 191 | 64 | 242 | 251 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.658 [0.644, 0.671] | 0.676 [0.652, 0.699] | 0.652 [0.636, 0.667] | 0.401 [0.388, 0.415] | 0.504 [0.488, 0.518] |
| six-head CNN, AdamW, MGDA | 0.637 [0.626, 0.648] | 0.719 [0.695, 0.742] | 0.609 [0.597, 0.621] | 0.388 [0.378, 0.399] | 0.504 [0.490, 0.518] |
| six-head CNN, AdamW, MGDA-GN | 0.683 [0.668, 0.697] | 0.641 [0.605, 0.672] | 0.698 [0.682, 0.713] | 0.423 [0.404, 0.441] | 0.509 [0.487, 0.531] |
| six-head CNN, AdamW, MGDA-LN | 0.683 [0.668, 0.697] | 0.809 [0.777, 0.840] | 0.640 [0.624, 0.656] | 0.437 [0.422, 0.451] | 0.567 [0.549, 0.585] |
| six-head CNN, AdamW, MGDA-LGN | 0.602 [0.586, 0.617] | 0.680 [0.648, 0.711] | 0.575 [0.557, 0.593] | 0.356 [0.341, 0.370] | 0.467 [0.449, 0.485] |
| six-head CNN, AdamW, SVD-PGA | 0.630 [0.616, 0.644] | 0.707 [0.676, 0.738] | 0.604 [0.589, 0.620] | 0.381 [0.367, 0.395] | 0.495 [0.477, 0.514] |
| six-head CNN, AdamW, OSNMF-PGA | 0.642 [0.625, 0.660] | 0.609 [0.582, 0.637] | 0.654 [0.632, 0.674] | 0.378 [0.360, 0.397] | 0.466 [0.446, 0.487] |
| six-head CNN, AdamW, UPGrad | 0.629 [0.617, 0.642] | 0.746 [0.719, 0.773] | 0.589 [0.575, 0.602] | 0.385 [0.374, 0.397] | 0.508 [0.493, 0.523] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 173 | 83 | 258 | 484 |
| six-head CNN, AdamW, MGDA | 184 | 72 | 290 | 452 |
| six-head CNN, AdamW, MGDA-GN | 164 | 92 | 224 | 518 |
| six-head CNN, AdamW, MGDA-LN | 207 | 49 | 267 | 475 |
| six-head CNN, AdamW, MGDA-LGN | 174 | 82 | 315 | 427 |
| six-head CNN, AdamW, SVD-PGA | 181 | 75 | 294 | 448 |
| six-head CNN, AdamW, OSNMF-PGA | 156 | 100 | 257 | 485 |
| six-head CNN, AdamW, UPGrad | 191 | 65 | 305 | 437 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.673 [0.661, 0.685] | 0.641 [0.625, 0.656] | 0.731 [0.712, 0.751] | 0.808 [0.796, 0.820] | 0.715 [0.702, 0.726] |
| six-head CNN, AdamW, MGDA | 0.657 [0.642, 0.672] | 0.619 [0.600, 0.637] | 0.726 [0.701, 0.753] | 0.799 [0.784, 0.816] | 0.697 [0.682, 0.712] |
| six-head CNN, AdamW, MGDA-GN | 0.687 [0.671, 0.703] | 0.688 [0.667, 0.708] | 0.687 [0.659, 0.715] | 0.795 [0.780, 0.810] | 0.737 [0.722, 0.752] |
| six-head CNN, AdamW, MGDA-LN | 0.678 [0.663, 0.692] | 0.664 [0.648, 0.681] | 0.704 [0.679, 0.729] | 0.798 [0.783, 0.813] | 0.725 [0.712, 0.738] |
| six-head CNN, AdamW, MGDA-LGN | 0.665 [0.647, 0.682] | 0.631 [0.609, 0.652] | 0.726 [0.698, 0.756] | 0.802 [0.784, 0.820] | 0.707 [0.689, 0.723] |
| six-head CNN, AdamW, SVD-PGA | 0.654 [0.639, 0.668] | 0.579 [0.560, 0.597] | 0.787 [0.765, 0.809] | 0.827 [0.811, 0.843] | 0.681 [0.665, 0.696] |
| six-head CNN, AdamW, OSNMF-PGA | 0.691 [0.676, 0.706] | 0.683 [0.664, 0.702] | 0.706 [0.679, 0.731] | 0.804 [0.789, 0.818] | 0.739 [0.725, 0.752] |
| six-head CNN, AdamW, UPGrad | 0.690 [0.676, 0.704] | 0.684 [0.667, 0.702] | 0.701 [0.676, 0.723] | 0.801 [0.788, 0.815] | 0.738 [0.726, 0.751] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 408 | 229 | 97 | 264 |
| six-head CNN, AdamW, MGDA | 394 | 243 | 99 | 262 |
| six-head CNN, AdamW, MGDA-GN | 438 | 199 | 113 | 248 |
| six-head CNN, AdamW, MGDA-LN | 423 | 214 | 107 | 254 |
| six-head CNN, AdamW, MGDA-LGN | 402 | 235 | 99 | 262 |
| six-head CNN, AdamW, SVD-PGA | 369 | 268 | 77 | 284 |
| six-head CNN, AdamW, OSNMF-PGA | 435 | 202 | 106 | 255 |
| six-head CNN, AdamW, UPGrad | 436 | 201 | 108 | 253 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.578 [0.560, 0.594] | 0.424 [0.399, 0.449] | 0.750 [0.730, 0.770] | 0.656 [0.633, 0.679] | 0.515 [0.491, 0.539] |
| six-head CNN, AdamW, MGDA | 0.561 [0.543, 0.580] | 0.399 [0.371, 0.427] | 0.744 [0.719, 0.770] | 0.637 [0.608, 0.665] | 0.491 [0.464, 0.517] |
| six-head CNN, AdamW, MGDA-GN | 0.596 [0.575, 0.618] | 0.503 [0.470, 0.535] | 0.702 [0.673, 0.730] | 0.655 [0.629, 0.680] | 0.569 [0.541, 0.596] |
| six-head CNN, AdamW, MGDA-LN | 0.584 [0.565, 0.602] | 0.462 [0.437, 0.487] | 0.722 [0.693, 0.747] | 0.651 [0.625, 0.676] | 0.541 [0.517, 0.564] |
| six-head CNN, AdamW, MGDA-LGN | 0.576 [0.555, 0.598] | 0.429 [0.399, 0.460] | 0.741 [0.710, 0.773] | 0.651 [0.620, 0.682] | 0.518 [0.488, 0.546] |
| six-head CNN, AdamW, SVD-PGA | 0.560 [0.543, 0.578] | 0.341 [0.316, 0.366] | 0.807 [0.784, 0.830] | 0.665 [0.634, 0.695] | 0.451 [0.424, 0.478] |
| six-head CNN, AdamW, OSNMF-PGA | 0.602 [0.582, 0.622] | 0.492 [0.462, 0.523] | 0.724 [0.696, 0.753] | 0.668 [0.642, 0.694] | 0.567 [0.541, 0.592] |
| six-head CNN, AdamW, UPGrad | 0.600 [0.582, 0.619] | 0.495 [0.470, 0.523] | 0.719 [0.693, 0.744] | 0.664 [0.640, 0.689] | 0.567 [0.544, 0.590] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 168 | 228 | 88 | 264 |
| six-head CNN, AdamW, MGDA | 158 | 238 | 90 | 262 |
| six-head CNN, AdamW, MGDA-GN | 199 | 197 | 105 | 247 |
| six-head CNN, AdamW, MGDA-LN | 183 | 213 | 98 | 254 |
| six-head CNN, AdamW, MGDA-LGN | 170 | 226 | 91 | 261 |
| six-head CNN, AdamW, SVD-PGA | 135 | 261 | 68 | 284 |
| six-head CNN, AdamW, OSNMF-PGA | 195 | 201 | 97 | 255 |
| six-head CNN, AdamW, UPGrad | 196 | 200 | 99 | 253 |
