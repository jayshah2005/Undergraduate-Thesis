# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.843 [0.826, 0.860] |
| six-head CNN, SGD, MGDA | 0.867 [0.852, 0.882] |
| six-head CNN, SGD, MGDA-GN | 0.824 [0.809, 0.839] |
| six-head CNN, SGD, MGDA-LN | 0.844 [0.829, 0.858] |
| six-head CNN, SGD, MGDA-LGN | 0.773 [0.756, 0.790] |
| six-head CNN, SGD, SVD-PGA | 0.775 [0.759, 0.790] |
| six-head CNN, SGD, OSNMF-PGA | 0.863 [0.853, 0.873] |
| six-head CNN, SGD, UPGrad | 0.892 [0.878, 0.905] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.956 | 0.940 |
| six-head CNN, SGD, LS | Cab Franc | 0.732 | 0.810 |
| six-head CNN, SGD, LS | Chardonnay | 0.916 | 0.923 |
| six-head CNN, SGD, LS | Vidal | 0.768 | 0.706 |
| six-head CNN, SGD, MGDA | Baco | 0.927 | 0.966 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.916 | 0.818 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.884 | 0.929 |
| six-head CNN, SGD, MGDA | Vidal | 0.740 | 0.764 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.940 | 0.896 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.772 | 0.781 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.956 | 0.869 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.628 | 0.727 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.915 | 0.946 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.804 | 0.838 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.964 | 0.855 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.692 | 0.733 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.944 | 0.783 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.716 | 0.678 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.928 | 0.951 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.504 | 0.660 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.923 | 0.935 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.840 | 0.631 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.724 | 0.923 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.612 | 0.683 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.996 | 0.950 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.864 | 0.745 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.980 | 0.950 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.612 | 0.805 |
| six-head CNN, SGD, UPGrad | Baco | 0.940 | 0.947 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.840 | 0.857 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.984 | 0.969 |
| six-head CNN, SGD, UPGrad | Vidal | 0.804 | 0.794 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237 | 0 | 4 | 7 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 183 | 7 | 60 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 8 | 229 | 13 |
| six-head CNN, SGD, LS | Vidal | 15 | 35 | 8 | 192 |
| six-head CNN, SGD, MGDA | Baco | 230 | 0 | 5 | 13 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 229 | 2 | 19 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 4 | 221 | 25 |
| six-head CNN, SGD, MGDA | Vidal | 8 | 47 | 10 | 185 |
| six-head CNN, SGD, MGDA-GN | Baco | 233 | 0 | 8 | 7 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 193 | 11 | 46 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 5 | 239 | 6 |
| six-head CNN, SGD, MGDA-GN | Vidal | 27 | 49 | 17 | 157 |
| six-head CNN, SGD, MGDA-LN | Baco | 227 | 0 | 9 | 12 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 1 | 201 | 6 | 42 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, MGDA-LN | Vidal | 12 | 39 | 26 | 173 |
| six-head CNN, SGD, MGDA-LGN | Baco | 234 | 1 | 1 | 12 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 19 | 179 | 5 | 47 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 12 | 232 | 6 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 46 | 72 | 6 | 126 |
| six-head CNN, SGD, SVD-PGA | Baco | 229 | 0 | 14 | 5 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 210 | 0 | 40 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 43 | 181 | 26 |
| six-head CNN, SGD, SVD-PGA | Vidal | 16 | 80 | 1 | 153 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 216 | 1 | 33 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 245 | 4 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 13 | 73 | 11 | 153 |
| six-head CNN, SGD, UPGrad | Baco | 233 | 0 | 5 | 10 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 210 | 0 | 40 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 2 | 246 | 2 |
| six-head CNN, SGD, UPGrad | Vidal | 13 | 33 | 3 | 201 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.592 [0.576, 0.608] | 0.580 [0.553, 0.608] | 0.598 [0.578, 0.619] | 0.428 [0.412, 0.445] | 0.493 [0.474, 0.512] |
| six-head CNN, SGD, MGDA | 0.586 [0.570, 0.600] | 0.553 [0.525, 0.576] | 0.602 [0.582, 0.621] | 0.418 [0.402, 0.434] | 0.476 [0.456, 0.493] |
| six-head CNN, SGD, MGDA-GN | 0.578 [0.564, 0.592] | 0.757 [0.737, 0.776] | 0.485 [0.467, 0.505] | 0.432 [0.421, 0.443] | 0.550 [0.537, 0.563] |
| six-head CNN, SGD, MGDA-LN | 0.624 [0.614, 0.636] | 0.635 [0.616, 0.655] | 0.619 [0.604, 0.633] | 0.463 [0.451, 0.475] | 0.536 [0.522, 0.548] |
| six-head CNN, SGD, MGDA-LGN | 0.640 [0.627, 0.652] | 0.588 [0.565, 0.608] | 0.667 [0.651, 0.684] | 0.478 [0.462, 0.492] | 0.527 [0.510, 0.542] |
| six-head CNN, SGD, SVD-PGA | 0.634 [0.619, 0.648] | 0.808 [0.776, 0.835] | 0.544 [0.527, 0.562] | 0.478 [0.465, 0.491] | 0.601 [0.584, 0.616] |
| six-head CNN, SGD, OSNMF-PGA | 0.567 [0.556, 0.579] | 0.773 [0.757, 0.784] | 0.460 [0.444, 0.477] | 0.425 [0.418, 0.434] | 0.549 [0.540, 0.558] |
| six-head CNN, SGD, UPGrad | 0.584 [0.571, 0.596] | 0.694 [0.675, 0.714] | 0.527 [0.511, 0.544] | 0.432 [0.420, 0.442] | 0.532 [0.519, 0.545] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 148 | 107 | 198 | 295 |
| six-head CNN, SGD, MGDA | 141 | 114 | 196 | 297 |
| six-head CNN, SGD, MGDA-GN | 193 | 62 | 254 | 239 |
| six-head CNN, SGD, MGDA-LN | 162 | 93 | 188 | 305 |
| six-head CNN, SGD, MGDA-LGN | 150 | 105 | 164 | 329 |
| six-head CNN, SGD, SVD-PGA | 206 | 49 | 225 | 268 |
| six-head CNN, SGD, OSNMF-PGA | 197 | 58 | 266 | 227 |
| six-head CNN, SGD, UPGrad | 177 | 78 | 233 | 260 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.648 [0.633, 0.662] | 0.578 [0.551, 0.605] | 0.673 [0.655, 0.691] | 0.379 [0.361, 0.395] | 0.457 [0.437, 0.476] |
| six-head CNN, SGD, MGDA | 0.668 [0.653, 0.682] | 0.551 [0.523, 0.574] | 0.709 [0.693, 0.725] | 0.395 [0.377, 0.412] | 0.460 [0.439, 0.478] |
| six-head CNN, SGD, MGDA-GN | 0.680 [0.669, 0.691] | 0.754 [0.734, 0.773] | 0.655 [0.642, 0.670] | 0.430 [0.418, 0.442] | 0.548 [0.534, 0.561] |
| six-head CNN, SGD, MGDA-LN | 0.692 [0.680, 0.703] | 0.633 [0.613, 0.652] | 0.713 [0.698, 0.728] | 0.432 [0.418, 0.446] | 0.513 [0.498, 0.527] |
| six-head CNN, SGD, MGDA-LGN | 0.692 [0.678, 0.706] | 0.586 [0.562, 0.605] | 0.729 [0.713, 0.745] | 0.427 [0.411, 0.446] | 0.494 [0.476, 0.511] |
| six-head CNN, SGD, SVD-PGA | 0.723 [0.711, 0.735] | 0.805 [0.773, 0.832] | 0.695 [0.683, 0.708] | 0.477 [0.463, 0.491] | 0.599 [0.581, 0.616] |
| six-head CNN, SGD, OSNMF-PGA | 0.659 [0.647, 0.670] | 0.770 [0.754, 0.781] | 0.621 [0.606, 0.635] | 0.412 [0.402, 0.422] | 0.537 [0.526, 0.547] |
| six-head CNN, SGD, UPGrad | 0.685 [0.675, 0.695] | 0.691 [0.668, 0.711] | 0.683 [0.671, 0.694] | 0.430 [0.418, 0.441] | 0.530 [0.516, 0.542] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 148 | 108 | 243 | 499 |
| six-head CNN, SGD, MGDA | 141 | 115 | 216 | 526 |
| six-head CNN, SGD, MGDA-GN | 193 | 63 | 256 | 486 |
| six-head CNN, SGD, MGDA-LN | 162 | 94 | 213 | 529 |
| six-head CNN, SGD, MGDA-LGN | 150 | 106 | 201 | 541 |
| six-head CNN, SGD, SVD-PGA | 206 | 50 | 226 | 516 |
| six-head CNN, SGD, OSNMF-PGA | 197 | 59 | 281 | 461 |
| six-head CNN, SGD, UPGrad | 177 | 79 | 235 | 507 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.674 [0.660, 0.688] | 0.661 [0.642, 0.680] | 0.698 [0.679, 0.717] | 0.794 [0.783, 0.806] | 0.722 [0.708, 0.735] |
| six-head CNN, SGD, MGDA | 0.655 [0.642, 0.670] | 0.642 [0.626, 0.659] | 0.679 [0.654, 0.706] | 0.779 [0.765, 0.795] | 0.704 [0.692, 0.718] |
| six-head CNN, SGD, MGDA-GN | 0.645 [0.633, 0.657] | 0.598 [0.584, 0.612] | 0.729 [0.704, 0.751] | 0.795 [0.781, 0.810] | 0.683 [0.671, 0.694] |
| six-head CNN, SGD, MGDA-LN | 0.670 [0.658, 0.682] | 0.634 [0.619, 0.650] | 0.734 [0.715, 0.753] | 0.808 [0.796, 0.820] | 0.711 [0.698, 0.723] |
| six-head CNN, SGD, MGDA-LGN | 0.619 [0.606, 0.633] | 0.538 [0.523, 0.554] | 0.762 [0.740, 0.784] | 0.800 [0.784, 0.816] | 0.644 [0.630, 0.658] |
| six-head CNN, SGD, SVD-PGA | 0.667 [0.650, 0.683] | 0.628 [0.608, 0.650] | 0.737 [0.712, 0.762] | 0.808 [0.792, 0.825] | 0.707 [0.690, 0.724] |
| six-head CNN, SGD, OSNMF-PGA | 0.666 [0.656, 0.676] | 0.575 [0.560, 0.589] | 0.828 [0.817, 0.839] | 0.855 [0.846, 0.864] | 0.687 [0.675, 0.698] |
| six-head CNN, SGD, UPGrad | 0.664 [0.652, 0.676] | 0.601 [0.584, 0.619] | 0.776 [0.759, 0.792] | 0.825 [0.814, 0.837] | 0.696 [0.682, 0.709] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 421 | 216 | 109 | 252 |
| six-head CNN, SGD, MGDA | 409 | 228 | 116 | 245 |
| six-head CNN, SGD, MGDA-GN | 381 | 256 | 98 | 263 |
| six-head CNN, SGD, MGDA-LN | 404 | 233 | 96 | 265 |
| six-head CNN, SGD, MGDA-LGN | 343 | 294 | 86 | 275 |
| six-head CNN, SGD, SVD-PGA | 400 | 237 | 95 | 266 |
| six-head CNN, SGD, OSNMF-PGA | 366 | 271 | 62 | 299 |
| six-head CNN, SGD, UPGrad | 383 | 254 | 81 | 280 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.584 [0.567, 0.603] | 0.470 [0.439, 0.500] | 0.713 [0.693, 0.733] | 0.648 [0.627, 0.670] | 0.545 [0.519, 0.570] |
| six-head CNN, SGD, MGDA | 0.556 [0.539, 0.575] | 0.434 [0.412, 0.460] | 0.693 [0.668, 0.722] | 0.614 [0.590, 0.640] | 0.509 [0.487, 0.532] |
| six-head CNN, SGD, MGDA-GN | 0.541 [0.525, 0.557] | 0.361 [0.341, 0.384] | 0.744 [0.719, 0.767] | 0.614 [0.587, 0.640] | 0.455 [0.434, 0.476] |
| six-head CNN, SGD, MGDA-LN | 0.576 [0.561, 0.592] | 0.422 [0.399, 0.444] | 0.750 [0.730, 0.767] | 0.655 [0.634, 0.676] | 0.513 [0.491, 0.536] |
| six-head CNN, SGD, MGDA-LGN | 0.519 [0.504, 0.533] | 0.290 [0.270, 0.311] | 0.776 [0.750, 0.798] | 0.593 [0.563, 0.624] | 0.390 [0.367, 0.413] |
| six-head CNN, SGD, SVD-PGA | 0.580 [0.559, 0.602] | 0.427 [0.396, 0.460] | 0.753 [0.724, 0.778] | 0.660 [0.630, 0.690] | 0.518 [0.489, 0.548] |
| six-head CNN, SGD, OSNMF-PGA | 0.578 [0.567, 0.588] | 0.336 [0.318, 0.354] | 0.849 [0.838, 0.861] | 0.715 [0.696, 0.735] | 0.457 [0.438, 0.477] |
| six-head CNN, SGD, UPGrad | 0.568 [0.552, 0.584] | 0.366 [0.341, 0.391] | 0.795 [0.778, 0.812] | 0.668 [0.643, 0.693] | 0.473 [0.446, 0.498] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 186 | 210 | 101 | 251 |
| six-head CNN, SGD, MGDA | 172 | 224 | 108 | 244 |
| six-head CNN, SGD, MGDA-GN | 143 | 253 | 90 | 262 |
| six-head CNN, SGD, MGDA-LN | 167 | 229 | 88 | 264 |
| six-head CNN, SGD, MGDA-LGN | 115 | 281 | 79 | 273 |
| six-head CNN, SGD, SVD-PGA | 169 | 227 | 87 | 265 |
| six-head CNN, SGD, OSNMF-PGA | 133 | 263 | 53 | 299 |
| six-head CNN, SGD, UPGrad | 145 | 251 | 72 | 280 |
