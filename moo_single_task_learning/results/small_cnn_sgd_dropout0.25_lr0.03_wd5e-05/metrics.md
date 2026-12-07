# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.890 [0.876, 0.903] |
| six-head CNN, SGD, MGDA | 0.846 [0.830, 0.862] |
| six-head CNN, SGD, MGDA-GN | 0.863 [0.848, 0.878] |
| six-head CNN, SGD, MGDA-LN | 0.859 [0.841, 0.877] |
| six-head CNN, SGD, MGDA-LGN | 0.851 [0.835, 0.867] |
| six-head CNN, SGD, SVD-PGA | 0.817 [0.800, 0.834] |
| six-head CNN, SGD, OSNMF-PGA | 0.855 [0.841, 0.868] |
| six-head CNN, SGD, UPGrad | 0.897 [0.884, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.952 | 0.925 |
| six-head CNN, SGD, LS | Cab Franc | 0.824 | 0.892 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.904 |
| six-head CNN, SGD, LS | Vidal | 0.804 | 0.834 |
| six-head CNN, SGD, MGDA | Baco | 0.964 | 0.956 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.724 | 0.804 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.988 | 0.895 |
| six-head CNN, SGD, MGDA | Vidal | 0.708 | 0.717 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.879 | 0.991 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.816 | 0.797 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.980 | 0.968 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.776 | 0.721 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.927 | 0.983 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.868 | 0.759 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.892 | 0.907 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.748 | 0.806 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.907 | 0.970 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.896 | 0.718 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.928 | 0.975 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.672 | 0.778 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.968 | 0.909 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.768 | 0.714 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.932 | 0.869 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.600 | 0.761 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.919 | 0.996 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.888 | 0.763 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.972 | 0.897 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.640 | 0.773 |
| six-head CNN, SGD, UPGrad | Baco | 0.976 | 0.953 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.828 | 0.859 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.972 | 0.972 |
| six-head CNN, SGD, UPGrad | Vidal | 0.812 | 0.802 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 236 | 0 | 11 | 1 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 206 | 10 | 34 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, LS | Vidal | 19 | 25 | 5 | 201 |
| six-head CNN, SGD, MGDA | Baco | 239 | 0 | 7 | 2 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 181 | 4 | 65 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, SGD, MGDA | Vidal | 11 | 44 | 18 | 177 |
| six-head CNN, SGD, MGDA-GN | Baco | 218 | 0 | 0 | 30 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 204 | 4 | 42 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 2 | 245 | 3 |
| six-head CNN, SGD, MGDA-GN | Vidal | 2 | 50 | 4 | 194 |
| six-head CNN, SGD, MGDA-LN | Baco | 230 | 0 | 15 | 3 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 217 | 5 | 28 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 13 | 223 | 14 |
| six-head CNN, SGD, MGDA-LN | Vidal | 4 | 56 | 3 | 187 |
| six-head CNN, SGD, MGDA-LGN | Baco | 225 | 0 | 3 | 20 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 224 | 1 | 25 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 15 | 232 | 3 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 7 | 73 | 2 | 168 |
| six-head CNN, SGD, SVD-PGA | Baco | 240 | 1 | 0 | 7 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 192 | 23 | 35 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 12 | 233 | 5 |
| six-head CNN, SGD, SVD-PGA | Vidal | 24 | 64 | 12 | 150 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 228 | 0 | 0 | 20 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 222 | 5 | 23 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 3 | 243 | 4 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 1 | 66 | 23 | 160 |
| six-head CNN, SGD, UPGrad | Baco | 242 | 0 | 1 | 5 |
| six-head CNN, SGD, UPGrad | Cab Franc | 2 | 207 | 3 | 38 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, UPGrad | Vidal | 10 | 34 | 3 | 203 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.599 [0.586, 0.611] | 0.635 [0.616, 0.651] | 0.580 [0.562, 0.596] | 0.439 [0.427, 0.451] | 0.519 [0.506, 0.531] |
| six-head CNN, SGD, MGDA | 0.575 [0.556, 0.594] | 0.510 [0.471, 0.549] | 0.609 [0.586, 0.631] | 0.402 [0.380, 0.424] | 0.450 [0.422, 0.477] |
| six-head CNN, SGD, MGDA-GN | 0.594 [0.579, 0.608] | 0.753 [0.733, 0.773] | 0.511 [0.491, 0.529] | 0.443 [0.432, 0.455] | 0.558 [0.545, 0.572] |
| six-head CNN, SGD, MGDA-LN | 0.640 [0.626, 0.656] | 0.671 [0.635, 0.706] | 0.625 [0.611, 0.641] | 0.480 [0.464, 0.497] | 0.560 [0.537, 0.583] |
| six-head CNN, SGD, MGDA-LGN | 0.624 [0.607, 0.642] | 0.733 [0.698, 0.769] | 0.568 [0.550, 0.586] | 0.468 [0.451, 0.484] | 0.571 [0.550, 0.591] |
| six-head CNN, SGD, SVD-PGA | 0.584 [0.575, 0.595] | 0.698 [0.682, 0.714] | 0.525 [0.513, 0.538] | 0.432 [0.423, 0.441] | 0.534 [0.523, 0.544] |
| six-head CNN, SGD, OSNMF-PGA | 0.561 [0.545, 0.576] | 0.686 [0.667, 0.706] | 0.497 [0.477, 0.517] | 0.414 [0.401, 0.425] | 0.516 [0.502, 0.529] |
| six-head CNN, SGD, UPGrad | 0.553 [0.540, 0.567] | 0.769 [0.745, 0.788] | 0.442 [0.426, 0.460] | 0.416 [0.406, 0.426] | 0.540 [0.527, 0.552] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 162 | 93 | 207 | 286 |
| six-head CNN, SGD, MGDA | 130 | 125 | 193 | 300 |
| six-head CNN, SGD, MGDA-GN | 192 | 63 | 241 | 252 |
| six-head CNN, SGD, MGDA-LN | 171 | 84 | 185 | 308 |
| six-head CNN, SGD, MGDA-LGN | 187 | 68 | 213 | 280 |
| six-head CNN, SGD, SVD-PGA | 178 | 77 | 234 | 259 |
| six-head CNN, SGD, OSNMF-PGA | 175 | 80 | 248 | 245 |
| six-head CNN, SGD, UPGrad | 196 | 59 | 275 | 218 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.697 [0.687, 0.707] | 0.633 [0.613, 0.648] | 0.720 [0.708, 0.732] | 0.438 [0.425, 0.450] | 0.518 [0.504, 0.529] |
| six-head CNN, SGD, MGDA | 0.613 [0.595, 0.633] | 0.508 [0.473, 0.547] | 0.650 [0.628, 0.671] | 0.333 [0.312, 0.355] | 0.402 [0.376, 0.429] |
| six-head CNN, SGD, MGDA-GN | 0.688 [0.677, 0.700] | 0.750 [0.730, 0.770] | 0.667 [0.654, 0.681] | 0.437 [0.425, 0.450] | 0.553 [0.539, 0.566] |
| six-head CNN, SGD, MGDA-LN | 0.722 [0.709, 0.735] | 0.668 [0.633, 0.703] | 0.741 [0.729, 0.753] | 0.471 [0.453, 0.489] | 0.553 [0.530, 0.575] |
| six-head CNN, SGD, MGDA-LGN | 0.695 [0.680, 0.710] | 0.730 [0.695, 0.766] | 0.683 [0.666, 0.698] | 0.443 [0.426, 0.460] | 0.552 [0.530, 0.574] |
| six-head CNN, SGD, SVD-PGA | 0.684 [0.676, 0.692] | 0.695 [0.680, 0.711] | 0.681 [0.671, 0.690] | 0.429 [0.420, 0.438] | 0.531 [0.520, 0.541] |
| six-head CNN, SGD, OSNMF-PGA | 0.661 [0.649, 0.673] | 0.684 [0.660, 0.703] | 0.654 [0.640, 0.668] | 0.405 [0.393, 0.418] | 0.509 [0.494, 0.522] |
| six-head CNN, SGD, UPGrad | 0.595 [0.581, 0.609] | 0.766 [0.746, 0.785] | 0.536 [0.520, 0.554] | 0.363 [0.353, 0.373] | 0.492 [0.480, 0.505] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 162 | 94 | 208 | 534 |
| six-head CNN, SGD, MGDA | 130 | 126 | 260 | 482 |
| six-head CNN, SGD, MGDA-GN | 192 | 64 | 247 | 495 |
| six-head CNN, SGD, MGDA-LN | 171 | 85 | 192 | 550 |
| six-head CNN, SGD, MGDA-LGN | 187 | 69 | 235 | 507 |
| six-head CNN, SGD, SVD-PGA | 178 | 78 | 237 | 505 |
| six-head CNN, SGD, OSNMF-PGA | 175 | 81 | 257 | 485 |
| six-head CNN, SGD, UPGrad | 196 | 60 | 344 | 398 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.661 [0.646, 0.675] | 0.584 [0.564, 0.603] | 0.798 [0.778, 0.817] | 0.836 [0.822, 0.849] | 0.688 [0.671, 0.703] |
| six-head CNN, SGD, MGDA | 0.695 [0.680, 0.710] | 0.739 [0.722, 0.757] | 0.618 [0.590, 0.645] | 0.773 [0.760, 0.788] | 0.756 [0.743, 0.769] |
| six-head CNN, SGD, MGDA-GN | 0.650 [0.638, 0.662] | 0.593 [0.579, 0.608] | 0.751 [0.729, 0.773] | 0.808 [0.794, 0.822] | 0.684 [0.672, 0.696] |
| six-head CNN, SGD, MGDA-LN | 0.670 [0.657, 0.684] | 0.645 [0.628, 0.662] | 0.715 [0.693, 0.737] | 0.800 [0.787, 0.813] | 0.714 [0.701, 0.727] |
| six-head CNN, SGD, MGDA-LGN | 0.690 [0.674, 0.706] | 0.706 [0.688, 0.725] | 0.662 [0.634, 0.690] | 0.787 [0.773, 0.801] | 0.744 [0.730, 0.759] |
| six-head CNN, SGD, SVD-PGA | 0.666 [0.650, 0.682] | 0.664 [0.645, 0.681] | 0.670 [0.643, 0.698] | 0.780 [0.765, 0.796] | 0.718 [0.704, 0.732] |
| six-head CNN, SGD, OSNMF-PGA | 0.664 [0.649, 0.677] | 0.644 [0.626, 0.659] | 0.701 [0.679, 0.726] | 0.792 [0.778, 0.806] | 0.710 [0.696, 0.722] |
| six-head CNN, SGD, UPGrad | 0.665 [0.650, 0.680] | 0.617 [0.598, 0.634] | 0.751 [0.726, 0.773] | 0.814 [0.798, 0.829] | 0.702 [0.686, 0.717] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 372 | 265 | 73 | 288 |
| six-head CNN, SGD, MGDA | 471 | 166 | 138 | 223 |
| six-head CNN, SGD, MGDA-GN | 378 | 259 | 90 | 271 |
| six-head CNN, SGD, MGDA-LN | 411 | 226 | 103 | 258 |
| six-head CNN, SGD, MGDA-LGN | 450 | 187 | 122 | 239 |
| six-head CNN, SGD, SVD-PGA | 423 | 214 | 119 | 242 |
| six-head CNN, SGD, OSNMF-PGA | 410 | 227 | 108 | 253 |
| six-head CNN, SGD, UPGrad | 393 | 244 | 90 | 271 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.578 [0.561, 0.592] | 0.366 [0.341, 0.391] | 0.815 [0.798, 0.835] | 0.690 [0.664, 0.716] | 0.479 [0.453, 0.502] |
| six-head CNN, SGD, MGDA | 0.616 [0.598, 0.635] | 0.604 [0.578, 0.629] | 0.631 [0.602, 0.659] | 0.648 [0.627, 0.668] | 0.625 [0.605, 0.645] |
| six-head CNN, SGD, MGDA-GN | 0.547 [0.529, 0.563] | 0.348 [0.323, 0.371] | 0.770 [0.747, 0.793] | 0.630 [0.602, 0.657] | 0.449 [0.423, 0.473] |
| six-head CNN, SGD, MGDA-LN | 0.576 [0.559, 0.594] | 0.439 [0.412, 0.465] | 0.730 [0.707, 0.753] | 0.647 [0.624, 0.670] | 0.523 [0.499, 0.547] |
| six-head CNN, SGD, MGDA-LGN | 0.611 [0.591, 0.631] | 0.553 [0.525, 0.581] | 0.676 [0.648, 0.705] | 0.658 [0.634, 0.680] | 0.601 [0.577, 0.623] |
| six-head CNN, SGD, SVD-PGA | 0.572 [0.553, 0.591] | 0.472 [0.447, 0.500] | 0.685 [0.656, 0.713] | 0.628 [0.603, 0.652] | 0.539 [0.516, 0.562] |
| six-head CNN, SGD, OSNMF-PGA | 0.571 [0.553, 0.590] | 0.439 [0.412, 0.467] | 0.719 [0.696, 0.742] | 0.637 [0.615, 0.663] | 0.520 [0.496, 0.545] |
| six-head CNN, SGD, UPGrad | 0.570 [0.551, 0.590] | 0.391 [0.361, 0.419] | 0.770 [0.744, 0.795] | 0.657 [0.629, 0.687] | 0.491 [0.461, 0.518] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 145 | 251 | 65 | 287 |
| six-head CNN, SGD, MGDA | 239 | 157 | 130 | 222 |
| six-head CNN, SGD, MGDA-GN | 138 | 258 | 81 | 271 |
| six-head CNN, SGD, MGDA-LN | 174 | 222 | 95 | 257 |
| six-head CNN, SGD, MGDA-LGN | 219 | 177 | 114 | 238 |
| six-head CNN, SGD, SVD-PGA | 187 | 209 | 111 | 241 |
| six-head CNN, SGD, OSNMF-PGA | 174 | 222 | 99 | 253 |
| six-head CNN, SGD, UPGrad | 155 | 241 | 81 | 271 |
