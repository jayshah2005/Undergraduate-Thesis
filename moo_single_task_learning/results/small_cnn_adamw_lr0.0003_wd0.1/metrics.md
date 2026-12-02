# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.907 [0.895, 0.919] |
| six-head CNN, AdamW, MGDA | 0.864 [0.848, 0.880] |
| six-head CNN, AdamW, MGDA-GN | 0.835 [0.819, 0.851] |
| six-head CNN, AdamW, MGDA-LN | 0.840 [0.825, 0.856] |
| six-head CNN, AdamW, MGDA-LGN | 0.872 [0.857, 0.887] |
| six-head CNN, AdamW, SVD-PGA | 0.860 [0.845, 0.875] |
| six-head CNN, AdamW, OSNMF-PGA | 0.858 [0.846, 0.870] |
| six-head CNN, AdamW, UPGrad | 0.886 [0.875, 0.897] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.968 | 0.988 |
| six-head CNN, AdamW, LS | Cab Franc | 0.812 | 0.864 |
| six-head CNN, AdamW, LS | Chardonnay | 0.992 | 0.976 |
| six-head CNN, AdamW, LS | Vidal | 0.856 | 0.805 |
| six-head CNN, AdamW, MGDA | Baco | 0.976 | 0.972 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.832 | 0.785 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.892 | 0.974 |
| six-head CNN, AdamW, MGDA | Vidal | 0.756 | 0.741 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.863 | 0.964 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.772 | 0.748 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.968 | 0.880 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.736 | 0.757 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.923 | 0.912 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.756 | 0.840 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.876 | 0.940 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.804 | 0.696 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.802 | 0.990 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.912 | 0.814 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.984 | 0.845 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.788 | 0.872 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.899 | 0.941 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.804 | 0.801 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.960 | 0.916 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.776 | 0.782 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.927 | 0.801 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.740 | 0.969 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.980 | 0.901 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.784 | 0.790 |
| six-head CNN, AdamW, UPGrad | Baco | 0.944 | 0.947 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.780 | 0.911 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.992 | 0.919 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.828 | 0.775 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 240 | 0 | 3 | 5 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 203 | 2 | 45 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 248 | 2 |
| six-head CNN, AdamW, LS | Vidal | 3 | 32 | 1 | 214 |
| six-head CNN, AdamW, MGDA | Baco | 242 | 0 | 1 | 5 |
| six-head CNN, AdamW, MGDA | Cab Franc | 1 | 208 | 0 | 41 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 7 | 223 | 20 |
| six-head CNN, AdamW, MGDA | Vidal | 6 | 50 | 5 | 189 |
| six-head CNN, AdamW, MGDA-GN | Baco | 214 | 9 | 22 | 3 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 1 | 193 | 7 | 49 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 7 | 55 | 4 | 184 |
| six-head CNN, AdamW, MGDA-LN | Baco | 229 | 0 | 13 | 6 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 1 | 189 | 1 | 59 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 4 | 4 | 219 | 23 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 17 | 32 | 0 | 201 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 199 | 1 | 40 | 8 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0 | 228 | 2 | 20 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 3 | 246 | 1 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 2 | 48 | 3 | 197 |
| six-head CNN, AdamW, SVD-PGA | Baco | 223 | 0 | 17 | 8 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 5 | 201 | 4 | 40 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 1 | 3 | 240 | 6 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 8 | 47 | 1 | 194 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 230 | 1 | 15 | 2 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 10 | 185 | 9 | 46 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 1 | 245 | 4 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 47 | 4 | 3 | 196 |
| six-head CNN, AdamW, UPGrad | Baco | 234 | 0 | 9 | 5 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 195 | 2 | 53 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 0 | 248 | 2 |
| six-head CNN, AdamW, UPGrad | Vidal | 13 | 19 | 11 | 207 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.568 [0.555, 0.582] | 0.690 [0.671, 0.710] | 0.505 [0.487, 0.523] | 0.419 [0.408, 0.430] | 0.521 [0.508, 0.534] |
| six-head CNN, AdamW, MGDA | 0.591 [0.570, 0.611] | 0.745 [0.710, 0.780] | 0.511 [0.485, 0.536] | 0.441 [0.424, 0.458] | 0.554 [0.532, 0.575] |
| six-head CNN, AdamW, MGDA-GN | 0.606 [0.591, 0.620] | 0.741 [0.710, 0.773] | 0.535 [0.521, 0.550] | 0.452 [0.439, 0.465] | 0.562 [0.543, 0.580] |
| six-head CNN, AdamW, MGDA-LN | 0.579 [0.564, 0.592] | 0.686 [0.667, 0.706] | 0.523 [0.505, 0.542] | 0.427 [0.415, 0.439] | 0.526 [0.513, 0.540] |
| six-head CNN, AdamW, MGDA-LGN | 0.606 [0.588, 0.622] | 0.655 [0.624, 0.686] | 0.580 [0.562, 0.598] | 0.447 [0.430, 0.462] | 0.531 [0.510, 0.550] |
| six-head CNN, AdamW, SVD-PGA | 0.587 [0.572, 0.602] | 0.780 [0.753, 0.808] | 0.487 [0.469, 0.505] | 0.440 [0.428, 0.453] | 0.563 [0.546, 0.579] |
| six-head CNN, AdamW, OSNMF-PGA | 0.592 [0.578, 0.607] | 0.655 [0.635, 0.671] | 0.560 [0.540, 0.580] | 0.435 [0.422, 0.448] | 0.523 [0.509, 0.535] |
| six-head CNN, AdamW, UPGrad | 0.598 [0.580, 0.614] | 0.714 [0.678, 0.745] | 0.538 [0.519, 0.556] | 0.444 [0.428, 0.459] | 0.547 [0.527, 0.567] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 176 | 79 | 244 | 249 |
| six-head CNN, AdamW, MGDA | 190 | 65 | 241 | 252 |
| six-head CNN, AdamW, MGDA-GN | 189 | 66 | 229 | 264 |
| six-head CNN, AdamW, MGDA-LN | 175 | 80 | 235 | 258 |
| six-head CNN, AdamW, MGDA-LGN | 167 | 88 | 207 | 286 |
| six-head CNN, AdamW, SVD-PGA | 199 | 56 | 253 | 240 |
| six-head CNN, AdamW, OSNMF-PGA | 167 | 88 | 217 | 276 |
| six-head CNN, AdamW, UPGrad | 182 | 73 | 228 | 265 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.649 [0.636, 0.661] | 0.688 [0.668, 0.707] | 0.636 [0.620, 0.652] | 0.395 [0.382, 0.407] | 0.501 [0.487, 0.515] |
| six-head CNN, AdamW, MGDA | 0.625 [0.608, 0.641] | 0.742 [0.707, 0.773] | 0.585 [0.565, 0.604] | 0.382 [0.366, 0.396] | 0.504 [0.484, 0.523] |
| six-head CNN, AdamW, MGDA-GN | 0.692 [0.680, 0.704] | 0.738 [0.703, 0.770] | 0.677 [0.664, 0.689] | 0.441 [0.427, 0.455] | 0.552 [0.533, 0.571] |
| six-head CNN, AdamW, MGDA-LN | 0.666 [0.654, 0.678] | 0.684 [0.664, 0.703] | 0.660 [0.646, 0.675] | 0.410 [0.397, 0.422] | 0.512 [0.499, 0.526] |
| six-head CNN, AdamW, MGDA-LGN | 0.700 [0.687, 0.712] | 0.652 [0.621, 0.684] | 0.717 [0.704, 0.729] | 0.443 [0.426, 0.459] | 0.528 [0.506, 0.548] |
| six-head CNN, AdamW, SVD-PGA | 0.685 [0.672, 0.698] | 0.777 [0.746, 0.805] | 0.654 [0.640, 0.667] | 0.436 [0.423, 0.450] | 0.559 [0.542, 0.575] |
| six-head CNN, AdamW, OSNMF-PGA | 0.658 [0.644, 0.672] | 0.652 [0.633, 0.668] | 0.660 [0.643, 0.677] | 0.399 [0.385, 0.413] | 0.495 [0.481, 0.508] |
| six-head CNN, AdamW, UPGrad | 0.694 [0.682, 0.707] | 0.711 [0.676, 0.742] | 0.689 [0.677, 0.702] | 0.441 [0.425, 0.456] | 0.544 [0.524, 0.563] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 176 | 80 | 270 | 472 |
| six-head CNN, AdamW, MGDA | 190 | 66 | 308 | 434 |
| six-head CNN, AdamW, MGDA-GN | 189 | 67 | 240 | 502 |
| six-head CNN, AdamW, MGDA-LN | 175 | 81 | 252 | 490 |
| six-head CNN, AdamW, MGDA-LGN | 167 | 89 | 210 | 532 |
| six-head CNN, AdamW, SVD-PGA | 199 | 57 | 257 | 485 |
| six-head CNN, AdamW, OSNMF-PGA | 167 | 89 | 252 | 490 |
| six-head CNN, AdamW, UPGrad | 182 | 74 | 231 | 511 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.668 [0.654, 0.681] | 0.623 [0.608, 0.639] | 0.748 [0.723, 0.773] | 0.814 [0.798, 0.829] | 0.706 [0.693, 0.719] |
| six-head CNN, AdamW, MGDA | 0.677 [0.665, 0.689] | 0.662 [0.647, 0.678] | 0.704 [0.687, 0.720] | 0.798 [0.788, 0.808] | 0.724 [0.712, 0.735] |
| six-head CNN, AdamW, MGDA-GN | 0.681 [0.666, 0.696] | 0.648 [0.630, 0.667] | 0.740 [0.712, 0.765] | 0.815 [0.798, 0.830] | 0.722 [0.708, 0.737] |
| six-head CNN, AdamW, MGDA-LN | 0.675 [0.659, 0.692] | 0.628 [0.608, 0.648] | 0.759 [0.731, 0.787] | 0.821 [0.804, 0.839] | 0.712 [0.696, 0.729] |
| six-head CNN, AdamW, MGDA-LGN | 0.664 [0.649, 0.680] | 0.637 [0.617, 0.658] | 0.712 [0.687, 0.737] | 0.796 [0.782, 0.811] | 0.708 [0.693, 0.723] |
| six-head CNN, AdamW, SVD-PGA | 0.670 [0.656, 0.685] | 0.630 [0.612, 0.648] | 0.742 [0.720, 0.767] | 0.812 [0.798, 0.827] | 0.709 [0.695, 0.723] |
| six-head CNN, AdamW, OSNMF-PGA | 0.695 [0.680, 0.709] | 0.684 [0.667, 0.702] | 0.715 [0.690, 0.740] | 0.809 [0.795, 0.823] | 0.741 [0.728, 0.754] |
| six-head CNN, AdamW, UPGrad | 0.672 [0.658, 0.686] | 0.598 [0.579, 0.615] | 0.803 [0.781, 0.825] | 0.843 [0.826, 0.859] | 0.700 [0.685, 0.715] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 397 | 240 | 91 | 270 |
| six-head CNN, AdamW, MGDA | 422 | 215 | 107 | 254 |
| six-head CNN, AdamW, MGDA-GN | 413 | 224 | 94 | 267 |
| six-head CNN, AdamW, MGDA-LN | 400 | 237 | 87 | 274 |
| six-head CNN, AdamW, MGDA-LGN | 406 | 231 | 104 | 257 |
| six-head CNN, AdamW, SVD-PGA | 401 | 236 | 93 | 268 |
| six-head CNN, AdamW, OSNMF-PGA | 436 | 201 | 103 | 258 |
| six-head CNN, AdamW, UPGrad | 381 | 256 | 71 | 290 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.571 [0.552, 0.588] | 0.396 [0.371, 0.422] | 0.767 [0.741, 0.793] | 0.657 [0.629, 0.685] | 0.494 [0.469, 0.518] |
| six-head CNN, AdamW, MGDA | 0.591 [0.576, 0.604] | 0.475 [0.452, 0.497] | 0.722 [0.705, 0.739] | 0.657 [0.640, 0.676] | 0.551 [0.532, 0.571] |
| six-head CNN, AdamW, MGDA-GN | 0.591 [0.571, 0.611] | 0.444 [0.417, 0.472] | 0.756 [0.727, 0.781] | 0.672 [0.644, 0.701] | 0.535 [0.508, 0.561] |
| six-head CNN, AdamW, MGDA-LN | 0.587 [0.566, 0.608] | 0.419 [0.386, 0.449] | 0.776 [0.747, 0.804] | 0.678 [0.647, 0.710] | 0.518 [0.487, 0.546] |
| six-head CNN, AdamW, MGDA-LGN | 0.580 [0.560, 0.600] | 0.449 [0.422, 0.477] | 0.727 [0.702, 0.753] | 0.650 [0.624, 0.677] | 0.531 [0.505, 0.557] |
| six-head CNN, AdamW, SVD-PGA | 0.579 [0.560, 0.599] | 0.417 [0.389, 0.447] | 0.761 [0.739, 0.784] | 0.663 [0.636, 0.691] | 0.512 [0.485, 0.539] |
| six-head CNN, AdamW, OSNMF-PGA | 0.608 [0.590, 0.627] | 0.497 [0.472, 0.525] | 0.733 [0.707, 0.759] | 0.677 [0.652, 0.703] | 0.574 [0.550, 0.598] |
| six-head CNN, AdamW, UPGrad | 0.579 [0.559, 0.599] | 0.361 [0.333, 0.389] | 0.824 [0.801, 0.849] | 0.698 [0.665, 0.732] | 0.476 [0.446, 0.505] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 157 | 239 | 82 | 270 |
| six-head CNN, AdamW, MGDA | 188 | 208 | 98 | 254 |
| six-head CNN, AdamW, MGDA-GN | 176 | 220 | 86 | 266 |
| six-head CNN, AdamW, MGDA-LN | 166 | 230 | 79 | 273 |
| six-head CNN, AdamW, MGDA-LGN | 178 | 218 | 96 | 256 |
| six-head CNN, AdamW, SVD-PGA | 165 | 231 | 84 | 268 |
| six-head CNN, AdamW, OSNMF-PGA | 197 | 199 | 94 | 258 |
| six-head CNN, AdamW, UPGrad | 143 | 253 | 62 | 290 |
