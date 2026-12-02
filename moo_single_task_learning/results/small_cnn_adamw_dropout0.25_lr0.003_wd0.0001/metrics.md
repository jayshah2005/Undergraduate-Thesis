# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.879 [0.867, 0.891] |
| six-head CNN, AdamW, MGDA | 0.827 [0.810, 0.843] |
| six-head CNN, AdamW, MGDA-GN | 0.812 [0.799, 0.824] |
| six-head CNN, AdamW, MGDA-LN | 0.805 [0.792, 0.816] |
| six-head CNN, AdamW, MGDA-LGN | 0.772 [0.754, 0.788] |
| six-head CNN, AdamW, SVD-PGA | 0.759 [0.743, 0.774] |
| six-head CNN, AdamW, OSNMF-PGA | 0.705 [0.688, 0.723] |
| six-head CNN, AdamW, UPGrad | 0.873 [0.860, 0.886] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.931 | 0.780 |
| six-head CNN, AdamW, LS | Cab Franc | 0.796 | 0.995 |
| six-head CNN, AdamW, LS | Chardonnay | 0.996 | 0.886 |
| six-head CNN, AdamW, LS | Vidal | 0.792 | 0.896 |
| six-head CNN, AdamW, MGDA | Baco | 0.770 | 0.990 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.788 | 0.743 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.984 | 0.939 |
| six-head CNN, AdamW, MGDA | Vidal | 0.764 | 0.687 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.839 | 0.673 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.692 | 0.972 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.960 | 0.876 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.756 | 0.797 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.734 | 0.984 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.752 | 0.870 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.992 | 0.634 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.740 | 0.898 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.883 | 0.956 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.592 | 0.695 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.836 | 0.917 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.776 | 0.591 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.790 | 0.990 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.800 | 0.680 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.840 | 0.680 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.604 | 0.766 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.573 | 0.959 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.716 | 0.792 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.988 | 0.559 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.544 | 0.747 |
| six-head CNN, AdamW, UPGrad | Baco | 0.972 | 0.938 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.840 | 0.802 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.996 | 0.929 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.684 | 0.810 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 231 | 0 | 6 | 11 |
| six-head CNN, AdamW, LS | Cab Franc | 25 | 199 | 15 | 11 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, LS | Vidal | 40 | 1 | 11 | 198 |
| six-head CNN, AdamW, MGDA | Baco | 191 | 17 | 5 | 35 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0 | 197 | 5 | 48 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, AdamW, MGDA | Vidal | 2 | 51 | 6 | 191 |
| six-head CNN, AdamW, MGDA-GN | Baco | 208 | 0 | 20 | 20 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 40 | 173 | 10 | 27 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 7 | 2 | 240 | 1 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 54 | 3 | 4 | 189 |
| six-head CNN, AdamW, MGDA-LN | Baco | 182 | 0 | 56 | 10 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 1 | 188 | 50 | 11 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 2 | 248 | 0 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 2 | 26 | 37 | 185 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 219 | 0 | 8 | 21 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0 | 148 | 5 | 97 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 25 | 209 | 16 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 10 | 40 | 6 | 194 |
| six-head CNN, AdamW, SVD-PGA | Baco | 196 | 1 | 47 | 4 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 1 | 200 | 8 | 41 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 39 | 210 | 1 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 1 | 54 | 44 | 151 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 142 | 1 | 85 | 20 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 6 | 179 | 42 | 23 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0 | 46 | 68 | 136 |
| six-head CNN, AdamW, UPGrad | Baco | 241 | 0 | 1 | 6 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 210 | 7 | 33 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, UPGrad | Vidal | 16 | 52 | 11 | 171 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.547 [0.535, 0.560] | 0.847 [0.820, 0.875] | 0.391 [0.379, 0.406] | 0.419 [0.409, 0.428] | 0.560 [0.547, 0.574] |
| six-head CNN, AdamW, MGDA | 0.560 [0.544, 0.576] | 0.565 [0.537, 0.588] | 0.558 [0.537, 0.578] | 0.398 [0.381, 0.413] | 0.467 [0.448, 0.485] |
| six-head CNN, AdamW, MGDA-GN | 0.607 [0.592, 0.623] | 0.655 [0.631, 0.678] | 0.582 [0.562, 0.602] | 0.448 [0.433, 0.463] | 0.532 [0.516, 0.548] |
| six-head CNN, AdamW, MGDA-LN | 0.561 [0.545, 0.576] | 0.694 [0.671, 0.718] | 0.493 [0.473, 0.511] | 0.415 [0.401, 0.427] | 0.519 [0.504, 0.534] |
| six-head CNN, AdamW, MGDA-LGN | 0.592 [0.576, 0.608] | 0.663 [0.639, 0.686] | 0.556 [0.535, 0.578] | 0.436 [0.421, 0.451] | 0.526 [0.508, 0.542] |
| six-head CNN, AdamW, SVD-PGA | 0.604 [0.588, 0.620] | 0.655 [0.631, 0.678] | 0.578 [0.556, 0.598] | 0.445 [0.430, 0.460] | 0.530 [0.515, 0.546] |
| six-head CNN, AdamW, OSNMF-PGA | 0.594 [0.576, 0.611] | 0.816 [0.784, 0.847] | 0.479 [0.456, 0.499] | 0.447 [0.434, 0.461] | 0.578 [0.561, 0.595] |
| six-head CNN, AdamW, UPGrad | 0.607 [0.594, 0.620] | 0.753 [0.725, 0.780] | 0.531 [0.515, 0.546] | 0.454 [0.442, 0.465] | 0.566 [0.551, 0.581] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 216 | 39 | 300 | 193 |
| six-head CNN, AdamW, MGDA | 144 | 111 | 218 | 275 |
| six-head CNN, AdamW, MGDA-GN | 167 | 88 | 206 | 287 |
| six-head CNN, AdamW, MGDA-LN | 177 | 78 | 250 | 243 |
| six-head CNN, AdamW, MGDA-LGN | 169 | 86 | 219 | 274 |
| six-head CNN, AdamW, SVD-PGA | 167 | 88 | 208 | 285 |
| six-head CNN, AdamW, OSNMF-PGA | 208 | 47 | 257 | 236 |
| six-head CNN, AdamW, UPGrad | 192 | 63 | 231 | 262 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.649 [0.639, 0.660] | 0.844 [0.816, 0.871] | 0.582 [0.571, 0.594] | 0.411 [0.401, 0.421] | 0.552 [0.538, 0.566] |
| six-head CNN, AdamW, MGDA | 0.607 [0.594, 0.619] | 0.562 [0.539, 0.590] | 0.623 [0.606, 0.637] | 0.340 [0.326, 0.353] | 0.424 [0.406, 0.440] |
| six-head CNN, AdamW, MGDA-GN | 0.646 [0.632, 0.660] | 0.652 [0.629, 0.676] | 0.644 [0.627, 0.662] | 0.387 [0.374, 0.401] | 0.486 [0.470, 0.502] |
| six-head CNN, AdamW, MGDA-LN | 0.660 [0.647, 0.673] | 0.691 [0.668, 0.715] | 0.650 [0.635, 0.664] | 0.405 [0.392, 0.419] | 0.511 [0.496, 0.526] |
| six-head CNN, AdamW, MGDA-LGN | 0.668 [0.653, 0.682] | 0.660 [0.637, 0.684] | 0.671 [0.654, 0.689] | 0.409 [0.393, 0.425] | 0.505 [0.489, 0.522] |
| six-head CNN, AdamW, SVD-PGA | 0.682 [0.668, 0.696] | 0.652 [0.629, 0.676] | 0.693 [0.675, 0.710] | 0.423 [0.406, 0.439] | 0.513 [0.496, 0.529] |
| six-head CNN, AdamW, OSNMF-PGA | 0.662 [0.645, 0.679] | 0.812 [0.785, 0.844] | 0.611 [0.590, 0.631] | 0.419 [0.404, 0.434] | 0.552 [0.534, 0.571] |
| six-head CNN, AdamW, UPGrad | 0.702 [0.692, 0.712] | 0.750 [0.727, 0.777] | 0.686 [0.675, 0.697] | 0.452 [0.440, 0.464] | 0.564 [0.549, 0.579] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 216 | 40 | 310 | 432 |
| six-head CNN, AdamW, MGDA | 144 | 112 | 280 | 462 |
| six-head CNN, AdamW, MGDA-GN | 167 | 89 | 264 | 478 |
| six-head CNN, AdamW, MGDA-LN | 177 | 79 | 260 | 482 |
| six-head CNN, AdamW, MGDA-LGN | 169 | 87 | 244 | 498 |
| six-head CNN, AdamW, SVD-PGA | 167 | 89 | 228 | 514 |
| six-head CNN, AdamW, OSNMF-PGA | 208 | 48 | 289 | 453 |
| six-head CNN, AdamW, UPGrad | 192 | 64 | 233 | 509 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.653 [0.641, 0.665] | 0.648 [0.634, 0.662] | 0.662 [0.640, 0.687] | 0.772 [0.759, 0.785] | 0.705 [0.694, 0.716] |
| six-head CNN, AdamW, MGDA | 0.669 [0.656, 0.681] | 0.626 [0.608, 0.644] | 0.745 [0.729, 0.762] | 0.813 [0.801, 0.824] | 0.707 [0.693, 0.721] |
| six-head CNN, AdamW, MGDA-GN | 0.674 [0.660, 0.687] | 0.625 [0.606, 0.642] | 0.762 [0.740, 0.784] | 0.822 [0.809, 0.836] | 0.710 [0.695, 0.724] |
| six-head CNN, AdamW, MGDA-LN | 0.700 [0.686, 0.714] | 0.689 [0.672, 0.706] | 0.720 [0.698, 0.742] | 0.813 [0.801, 0.826] | 0.746 [0.733, 0.759] |
| six-head CNN, AdamW, MGDA-LGN | 0.664 [0.648, 0.680] | 0.666 [0.647, 0.686] | 0.662 [0.634, 0.693] | 0.777 [0.761, 0.793] | 0.717 [0.702, 0.731] |
| six-head CNN, AdamW, SVD-PGA | 0.688 [0.674, 0.701] | 0.692 [0.677, 0.708] | 0.681 [0.657, 0.706] | 0.793 [0.780, 0.806] | 0.739 [0.727, 0.751] |
| six-head CNN, AdamW, OSNMF-PGA | 0.656 [0.642, 0.670] | 0.584 [0.567, 0.601] | 0.784 [0.762, 0.806] | 0.827 [0.811, 0.842] | 0.684 [0.670, 0.699] |
| six-head CNN, AdamW, UPGrad | 0.699 [0.686, 0.712] | 0.673 [0.658, 0.689] | 0.745 [0.723, 0.767] | 0.823 [0.811, 0.837] | 0.741 [0.729, 0.754] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 413 | 224 | 122 | 239 |
| six-head CNN, AdamW, MGDA | 399 | 238 | 92 | 269 |
| six-head CNN, AdamW, MGDA-GN | 398 | 239 | 86 | 275 |
| six-head CNN, AdamW, MGDA-LN | 439 | 198 | 101 | 260 |
| six-head CNN, AdamW, MGDA-LGN | 424 | 213 | 122 | 239 |
| six-head CNN, AdamW, SVD-PGA | 441 | 196 | 115 | 246 |
| six-head CNN, AdamW, OSNMF-PGA | 372 | 265 | 78 | 283 |
| six-head CNN, AdamW, UPGrad | 429 | 208 | 92 | 269 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.552 [0.536, 0.568] | 0.439 [0.417, 0.460] | 0.679 [0.653, 0.705] | 0.606 [0.585, 0.628] | 0.510 [0.490, 0.529] |
| six-head CNN, AdamW, MGDA | 0.582 [0.566, 0.598] | 0.422 [0.394, 0.447] | 0.761 [0.744, 0.778] | 0.665 [0.643, 0.685] | 0.516 [0.491, 0.540] |
| six-head CNN, AdamW, MGDA-GN | 0.588 [0.572, 0.606] | 0.419 [0.394, 0.444] | 0.778 [0.756, 0.801] | 0.680 [0.656, 0.706] | 0.519 [0.494, 0.543] |
| six-head CNN, AdamW, MGDA-LN | 0.614 [0.595, 0.631] | 0.503 [0.475, 0.528] | 0.739 [0.716, 0.761] | 0.684 [0.661, 0.706] | 0.579 [0.556, 0.602] |
| six-head CNN, AdamW, MGDA-LGN | 0.574 [0.552, 0.595] | 0.480 [0.455, 0.508] | 0.679 [0.648, 0.710] | 0.627 [0.601, 0.654] | 0.544 [0.519, 0.569] |
| six-head CNN, AdamW, SVD-PGA | 0.600 [0.583, 0.618] | 0.513 [0.490, 0.538] | 0.699 [0.673, 0.722] | 0.657 [0.635, 0.679] | 0.576 [0.555, 0.596] |
| six-head CNN, AdamW, OSNMF-PGA | 0.557 [0.540, 0.575] | 0.338 [0.311, 0.366] | 0.804 [0.781, 0.827] | 0.660 [0.629, 0.690] | 0.447 [0.419, 0.475] |
| six-head CNN, AdamW, UPGrad | 0.612 [0.596, 0.630] | 0.477 [0.455, 0.503] | 0.764 [0.741, 0.787] | 0.695 [0.673, 0.719] | 0.566 [0.544, 0.588] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 174 | 222 | 113 | 239 |
| six-head CNN, AdamW, MGDA | 167 | 229 | 84 | 268 |
| six-head CNN, AdamW, MGDA-GN | 166 | 230 | 78 | 274 |
| six-head CNN, AdamW, MGDA-LN | 199 | 197 | 92 | 260 |
| six-head CNN, AdamW, MGDA-LGN | 190 | 206 | 113 | 239 |
| six-head CNN, AdamW, SVD-PGA | 203 | 193 | 106 | 246 |
| six-head CNN, AdamW, OSNMF-PGA | 134 | 262 | 69 | 283 |
| six-head CNN, AdamW, UPGrad | 189 | 207 | 83 | 269 |
