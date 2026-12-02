# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.888 [0.875, 0.900] |
| six-head CNN, AdamW, MGDA | 0.846 [0.832, 0.859] |
| six-head CNN, AdamW, MGDA-GN | 0.874 [0.864, 0.884] |
| six-head CNN, AdamW, MGDA-LN | 0.882 [0.867, 0.898] |
| six-head CNN, AdamW, MGDA-LGN | 0.835 [0.818, 0.852] |
| six-head CNN, AdamW, SVD-PGA | 0.844 [0.831, 0.857] |
| six-head CNN, AdamW, OSNMF-PGA | 0.870 [0.855, 0.884] |
| six-head CNN, AdamW, UPGrad | 0.885 [0.873, 0.897] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.911 | 1.000 |
| six-head CNN, AdamW, LS | Cab Franc | 0.864 | 0.809 |
| six-head CNN, AdamW, LS | Chardonnay | 0.980 | 0.932 |
| six-head CNN, AdamW, LS | Vidal | 0.796 | 0.822 |
| six-head CNN, AdamW, MGDA | Baco | 0.907 | 0.991 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.928 | 0.672 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.784 | 0.920 |
| six-head CNN, AdamW, MGDA | Vidal | 0.764 | 0.897 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.948 | 0.799 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.768 | 0.950 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.996 | 0.899 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.784 | 0.871 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.923 | 0.916 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.872 | 0.799 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.980 | 0.972 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.752 | 0.843 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.907 | 0.904 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.596 | 0.871 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.992 | 0.867 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.844 | 0.723 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.891 | 0.921 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.956 | 0.720 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.776 | 0.882 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.752 | 0.913 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.931 | 0.868 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.820 | 0.887 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.968 | 0.934 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.760 | 0.785 |
| six-head CNN, AdamW, UPGrad | Baco | 0.948 | 0.858 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.856 | 0.853 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.956 | 0.956 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.780 | 0.874 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 226 | 1 | 15 | 6 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 216 | 2 | 32 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, AdamW, LS | Vidal | 0 | 50 | 1 | 199 |
| six-head CNN, AdamW, MGDA | Baco | 225 | 9 | 11 | 3 |
| six-head CNN, AdamW, MGDA | Cab Franc | 2 | 232 | 0 | 16 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 51 | 196 | 3 |
| six-head CNN, AdamW, MGDA | Vidal | 0 | 53 | 6 | 191 |
| six-head CNN, AdamW, MGDA-GN | Baco | 235 | 0 | 3 | 10 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 18 | 192 | 21 | 19 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 1 | 0 | 249 | 0 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 40 | 10 | 4 | 196 |
| six-head CNN, AdamW, MGDA-LN | Baco | 229 | 1 | 1 | 17 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 9 | 218 | 6 | 17 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 2 | 2 | 245 | 1 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 10 | 52 | 0 | 188 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 225 | 1 | 15 | 7 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 18 | 149 | 11 | 72 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 0 | 248 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 6 | 21 | 12 | 211 |
| six-head CNN, AdamW, SVD-PGA | Baco | 221 | 2 | 23 | 2 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 1 | 239 | 0 | 10 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 1 | 49 | 194 | 6 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 17 | 42 | 3 | 188 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 231 | 1 | 11 | 5 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0 | 205 | 2 | 43 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 1 | 3 | 242 | 4 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 34 | 22 | 4 | 190 |
| six-head CNN, AdamW, UPGrad | Baco | 235 | 0 | 10 | 3 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 12 | 214 | 1 | 23 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 9 | 0 | 239 | 2 |
| six-head CNN, AdamW, UPGrad | Vidal | 18 | 37 | 0 | 195 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.612 [0.596, 0.627] | 0.671 [0.655, 0.682] | 0.582 [0.560, 0.602] | 0.454 [0.439, 0.468] | 0.541 [0.528, 0.554] |
| six-head CNN, AdamW, MGDA | 0.544 [0.528, 0.560] | 0.647 [0.624, 0.667] | 0.491 [0.469, 0.513] | 0.397 [0.383, 0.410] | 0.492 [0.476, 0.507] |
| six-head CNN, AdamW, MGDA-GN | 0.583 [0.567, 0.599] | 0.655 [0.624, 0.682] | 0.546 [0.527, 0.566] | 0.427 [0.411, 0.443] | 0.517 [0.496, 0.536] |
| six-head CNN, AdamW, MGDA-LN | 0.615 [0.596, 0.634] | 0.600 [0.569, 0.635] | 0.623 [0.600, 0.643] | 0.451 [0.432, 0.472] | 0.515 [0.492, 0.541] |
| six-head CNN, AdamW, MGDA-LGN | 0.574 [0.553, 0.594] | 0.718 [0.682, 0.753] | 0.499 [0.475, 0.523] | 0.426 [0.408, 0.442] | 0.534 [0.513, 0.555] |
| six-head CNN, AdamW, SVD-PGA | 0.574 [0.555, 0.592] | 0.780 [0.753, 0.808] | 0.467 [0.442, 0.491] | 0.431 [0.416, 0.445] | 0.555 [0.537, 0.572] |
| six-head CNN, AdamW, OSNMF-PGA | 0.588 [0.572, 0.606] | 0.690 [0.667, 0.714] | 0.535 [0.513, 0.558] | 0.435 [0.421, 0.450] | 0.533 [0.517, 0.550] |
| six-head CNN, AdamW, UPGrad | 0.602 [0.586, 0.618] | 0.733 [0.702, 0.761] | 0.533 [0.515, 0.554] | 0.448 [0.435, 0.463] | 0.557 [0.538, 0.574] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 171 | 84 | 206 | 287 |
| six-head CNN, AdamW, MGDA | 165 | 90 | 251 | 242 |
| six-head CNN, AdamW, MGDA-GN | 167 | 88 | 224 | 269 |
| six-head CNN, AdamW, MGDA-LN | 153 | 102 | 186 | 307 |
| six-head CNN, AdamW, MGDA-LGN | 183 | 72 | 247 | 246 |
| six-head CNN, AdamW, SVD-PGA | 199 | 56 | 263 | 230 |
| six-head CNN, AdamW, OSNMF-PGA | 176 | 79 | 229 | 264 |
| six-head CNN, AdamW, UPGrad | 187 | 68 | 230 | 263 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.676 [0.662, 0.690] | 0.668 [0.652, 0.680] | 0.679 [0.663, 0.697] | 0.418 [0.404, 0.433] | 0.514 [0.501, 0.527] |
| six-head CNN, AdamW, MGDA | 0.612 [0.599, 0.626] | 0.645 [0.621, 0.664] | 0.601 [0.584, 0.617] | 0.358 [0.345, 0.371] | 0.460 [0.445, 0.475] |
| six-head CNN, AdamW, MGDA-GN | 0.682 [0.669, 0.695] | 0.652 [0.621, 0.684] | 0.693 [0.679, 0.706] | 0.423 [0.407, 0.439] | 0.513 [0.492, 0.532] |
| six-head CNN, AdamW, MGDA-LN | 0.706 [0.692, 0.720] | 0.598 [0.562, 0.633] | 0.744 [0.729, 0.759] | 0.446 [0.427, 0.466] | 0.511 [0.487, 0.534] |
| six-head CNN, AdamW, MGDA-LGN | 0.637 [0.620, 0.654] | 0.715 [0.680, 0.754] | 0.611 [0.592, 0.629] | 0.388 [0.371, 0.405] | 0.503 [0.481, 0.525] |
| six-head CNN, AdamW, SVD-PGA | 0.636 [0.618, 0.652] | 0.777 [0.750, 0.801] | 0.588 [0.566, 0.608] | 0.394 [0.379, 0.408] | 0.523 [0.505, 0.540] |
| six-head CNN, AdamW, OSNMF-PGA | 0.655 [0.641, 0.669] | 0.688 [0.664, 0.711] | 0.644 [0.627, 0.662] | 0.400 [0.386, 0.415] | 0.506 [0.490, 0.522] |
| six-head CNN, AdamW, UPGrad | 0.686 [0.672, 0.700] | 0.730 [0.699, 0.762] | 0.671 [0.655, 0.687] | 0.434 [0.419, 0.450] | 0.544 [0.526, 0.563] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 171 | 85 | 238 | 504 |
| six-head CNN, AdamW, MGDA | 165 | 91 | 296 | 446 |
| six-head CNN, AdamW, MGDA-GN | 167 | 89 | 228 | 514 |
| six-head CNN, AdamW, MGDA-LN | 153 | 103 | 190 | 552 |
| six-head CNN, AdamW, MGDA-LGN | 183 | 73 | 289 | 453 |
| six-head CNN, AdamW, SVD-PGA | 199 | 57 | 306 | 436 |
| six-head CNN, AdamW, OSNMF-PGA | 176 | 80 | 264 | 478 |
| six-head CNN, AdamW, UPGrad | 187 | 69 | 244 | 498 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.658 [0.643, 0.672] | 0.592 [0.575, 0.609] | 0.776 [0.751, 0.798] | 0.823 [0.806, 0.839] | 0.689 [0.674, 0.702] |
| six-head CNN, AdamW, MGDA | 0.681 [0.665, 0.698] | 0.662 [0.641, 0.684] | 0.715 [0.690, 0.742] | 0.804 [0.790, 0.820] | 0.726 [0.710, 0.742] |
| six-head CNN, AdamW, MGDA-GN | 0.673 [0.658, 0.689] | 0.672 [0.653, 0.691] | 0.676 [0.651, 0.701] | 0.785 [0.771, 0.799] | 0.724 [0.710, 0.739] |
| six-head CNN, AdamW, MGDA-LN | 0.674 [0.658, 0.690] | 0.651 [0.631, 0.670] | 0.715 [0.690, 0.742] | 0.801 [0.786, 0.817] | 0.719 [0.703, 0.733] |
| six-head CNN, AdamW, MGDA-LGN | 0.673 [0.655, 0.691] | 0.670 [0.647, 0.692] | 0.679 [0.648, 0.709] | 0.786 [0.770, 0.804] | 0.724 [0.707, 0.741] |
| six-head CNN, AdamW, SVD-PGA | 0.663 [0.648, 0.678] | 0.623 [0.604, 0.642] | 0.734 [0.706, 0.762] | 0.805 [0.788, 0.822] | 0.703 [0.688, 0.717] |
| six-head CNN, AdamW, OSNMF-PGA | 0.691 [0.681, 0.701] | 0.680 [0.669, 0.691] | 0.712 [0.695, 0.731] | 0.806 [0.797, 0.817] | 0.738 [0.729, 0.747] |
| six-head CNN, AdamW, UPGrad | 0.681 [0.665, 0.696] | 0.634 [0.615, 0.651] | 0.765 [0.737, 0.789] | 0.826 [0.809, 0.843] | 0.718 [0.702, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 377 | 260 | 81 | 280 |
| six-head CNN, AdamW, MGDA | 422 | 215 | 103 | 258 |
| six-head CNN, AdamW, MGDA-GN | 428 | 209 | 117 | 244 |
| six-head CNN, AdamW, MGDA-LN | 415 | 222 | 103 | 258 |
| six-head CNN, AdamW, MGDA-LGN | 427 | 210 | 116 | 245 |
| six-head CNN, AdamW, SVD-PGA | 397 | 240 | 96 | 265 |
| six-head CNN, AdamW, OSNMF-PGA | 433 | 204 | 104 | 257 |
| six-head CNN, AdamW, UPGrad | 404 | 233 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.559 [0.540, 0.578] | 0.348 [0.323, 0.376] | 0.795 [0.770, 0.821] | 0.657 [0.624, 0.690] | 0.455 [0.428, 0.483] |
| six-head CNN, AdamW, MGDA | 0.599 [0.578, 0.619] | 0.480 [0.447, 0.510] | 0.733 [0.707, 0.759] | 0.669 [0.643, 0.696] | 0.559 [0.530, 0.586] |
| six-head CNN, AdamW, MGDA-GN | 0.584 [0.565, 0.602] | 0.490 [0.462, 0.518] | 0.690 [0.665, 0.716] | 0.640 [0.617, 0.662] | 0.555 [0.530, 0.578] |
| six-head CNN, AdamW, MGDA-LN | 0.594 [0.575, 0.614] | 0.472 [0.444, 0.497] | 0.730 [0.702, 0.759] | 0.663 [0.637, 0.690] | 0.552 [0.528, 0.576] |
| six-head CNN, AdamW, MGDA-LGN | 0.594 [0.571, 0.616] | 0.505 [0.472, 0.538] | 0.693 [0.662, 0.724] | 0.649 [0.622, 0.676] | 0.568 [0.540, 0.596] |
| six-head CNN, AdamW, SVD-PGA | 0.570 [0.549, 0.588] | 0.407 [0.379, 0.434] | 0.753 [0.724, 0.781] | 0.649 [0.619, 0.680] | 0.500 [0.472, 0.526] |
| six-head CNN, AdamW, OSNMF-PGA | 0.602 [0.590, 0.615] | 0.487 [0.470, 0.505] | 0.730 [0.713, 0.750] | 0.670 [0.653, 0.688] | 0.564 [0.549, 0.580] |
| six-head CNN, AdamW, UPGrad | 0.586 [0.564, 0.606] | 0.412 [0.381, 0.442] | 0.781 [0.753, 0.807] | 0.679 [0.647, 0.711] | 0.513 [0.483, 0.541] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 138 | 258 | 72 | 280 |
| six-head CNN, AdamW, MGDA | 190 | 206 | 94 | 258 |
| six-head CNN, AdamW, MGDA-GN | 194 | 202 | 109 | 243 |
| six-head CNN, AdamW, MGDA-LN | 187 | 209 | 95 | 257 |
| six-head CNN, AdamW, MGDA-LGN | 200 | 196 | 108 | 244 |
| six-head CNN, AdamW, SVD-PGA | 161 | 235 | 87 | 265 |
| six-head CNN, AdamW, OSNMF-PGA | 193 | 203 | 95 | 257 |
| six-head CNN, AdamW, UPGrad | 163 | 233 | 77 | 275 |
