# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.888 [0.874, 0.901] |
| six-head CNN, AdamW, MGDA | 0.901 [0.890, 0.912] |
| six-head CNN, AdamW, MGDA-GN | 0.856 [0.843, 0.868] |
| six-head CNN, AdamW, MGDA-LN | 0.819 [0.804, 0.834] |
| six-head CNN, AdamW, MGDA-LGN | 0.825 [0.808, 0.841] |
| six-head CNN, AdamW, SVD-PGA | 0.844 [0.828, 0.861] |
| six-head CNN, AdamW, OSNMF-PGA | 0.857 [0.843, 0.871] |
| six-head CNN, AdamW, UPGrad | 0.874 [0.860, 0.887] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.919 | 0.991 |
| six-head CNN, AdamW, LS | Cab Franc | 0.832 | 0.819 |
| six-head CNN, AdamW, LS | Chardonnay | 0.992 | 0.932 |
| six-head CNN, AdamW, LS | Vidal | 0.808 | 0.815 |
| six-head CNN, AdamW, MGDA | Baco | 0.956 | 0.919 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.864 | 0.854 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.988 | 0.969 |
| six-head CNN, AdamW, MGDA | Vidal | 0.796 | 0.858 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.911 | 0.825 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.744 | 0.903 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.992 | 0.954 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.776 | 0.752 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.863 | 0.888 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.632 | 0.888 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.984 | 0.863 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.796 | 0.677 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.806 | 0.881 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.716 | 0.810 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.976 | 0.921 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.800 | 0.702 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.863 | 1.000 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.788 | 0.776 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.960 | 0.886 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.764 | 0.737 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.806 | 0.971 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.748 | 0.890 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.984 | 0.863 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.888 | 0.747 |
| six-head CNN, AdamW, UPGrad | Baco | 0.940 | 0.963 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.812 | 0.839 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.936 | 0.967 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.808 | 0.743 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 228 | 0 | 18 | 2 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 208 | 0 | 42 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 248 | 2 |
| six-head CNN, AdamW, LS | Vidal | 2 | 46 | 0 | 202 |
| six-head CNN, AdamW, MGDA | Baco | 237 | 1 | 6 | 4 |
| six-head CNN, AdamW, MGDA | Cab Franc | 7 | 216 | 1 | 26 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, AdamW, MGDA | Vidal | 14 | 36 | 1 | 199 |
| six-head CNN, AdamW, MGDA-GN | Baco | 226 | 0 | 1 | 21 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 12 | 186 | 10 | 42 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 1 | 248 | 1 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 36 | 19 | 1 | 194 |
| six-head CNN, AdamW, MGDA-LN | Baco | 214 | 0 | 29 | 5 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0 | 158 | 5 | 87 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 1 | 246 | 3 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 27 | 19 | 5 | 199 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 200 | 2 | 15 | 31 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 16 | 179 | 5 | 50 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 1 | 1 | 244 | 4 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 10 | 39 | 1 | 200 |
| six-head CNN, AdamW, SVD-PGA | Baco | 214 | 2 | 24 | 8 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0 | 197 | 2 | 51 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 1 | 240 | 9 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0 | 54 | 5 | 191 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 200 | 1 | 34 | 13 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0 | 187 | 3 | 60 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 2 | 246 | 2 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 6 | 20 | 2 | 222 |
| six-head CNN, AdamW, UPGrad | Baco | 233 | 0 | 7 | 8 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 203 | 1 | 46 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 0 | 234 | 16 |
| six-head CNN, AdamW, UPGrad | Vidal | 9 | 39 | 0 | 202 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.548 [0.536, 0.560] | 0.702 [0.678, 0.725] | 0.469 [0.454, 0.483] | 0.406 [0.395, 0.416] | 0.514 [0.500, 0.529] |
| six-head CNN, AdamW, MGDA | 0.580 [0.566, 0.595] | 0.494 [0.467, 0.518] | 0.625 [0.609, 0.641] | 0.405 [0.388, 0.422] | 0.445 [0.426, 0.464] |
| six-head CNN, AdamW, MGDA-GN | 0.586 [0.570, 0.602] | 0.694 [0.671, 0.718] | 0.529 [0.509, 0.550] | 0.433 [0.419, 0.446] | 0.533 [0.518, 0.548] |
| six-head CNN, AdamW, MGDA-LN | 0.547 [0.531, 0.563] | 0.796 [0.761, 0.827] | 0.418 [0.400, 0.436] | 0.414 [0.401, 0.427] | 0.545 [0.526, 0.562] |
| six-head CNN, AdamW, MGDA-LGN | 0.588 [0.575, 0.602] | 0.667 [0.643, 0.686] | 0.548 [0.531, 0.564] | 0.433 [0.421, 0.445] | 0.525 [0.509, 0.539] |
| six-head CNN, AdamW, SVD-PGA | 0.574 [0.556, 0.591] | 0.604 [0.576, 0.631] | 0.558 [0.538, 0.582] | 0.414 [0.397, 0.431] | 0.491 [0.471, 0.511] |
| six-head CNN, AdamW, OSNMF-PGA | 0.584 [0.564, 0.603] | 0.812 [0.776, 0.847] | 0.467 [0.442, 0.491] | 0.440 [0.425, 0.455] | 0.571 [0.550, 0.590] |
| six-head CNN, AdamW, UPGrad | 0.582 [0.564, 0.599] | 0.741 [0.710, 0.773] | 0.499 [0.479, 0.519] | 0.433 [0.419, 0.448] | 0.547 [0.528, 0.565] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 179 | 76 | 262 | 231 |
| six-head CNN, AdamW, MGDA | 126 | 129 | 185 | 308 |
| six-head CNN, AdamW, MGDA-GN | 177 | 78 | 232 | 261 |
| six-head CNN, AdamW, MGDA-LN | 203 | 52 | 287 | 206 |
| six-head CNN, AdamW, MGDA-LGN | 170 | 85 | 223 | 270 |
| six-head CNN, AdamW, SVD-PGA | 154 | 101 | 218 | 275 |
| six-head CNN, AdamW, OSNMF-PGA | 207 | 48 | 263 | 230 |
| six-head CNN, AdamW, UPGrad | 189 | 66 | 247 | 246 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.606 [0.595, 0.617] | 0.699 [0.672, 0.723] | 0.574 [0.562, 0.586] | 0.362 [0.351, 0.372] | 0.477 [0.462, 0.490] |
| six-head CNN, AdamW, MGDA | 0.674 [0.662, 0.686] | 0.492 [0.465, 0.520] | 0.737 [0.724, 0.751] | 0.393 [0.375, 0.410] | 0.437 [0.417, 0.456] |
| six-head CNN, AdamW, MGDA-GN | 0.665 [0.650, 0.679] | 0.691 [0.668, 0.715] | 0.656 [0.639, 0.674] | 0.410 [0.395, 0.425] | 0.515 [0.498, 0.531] |
| six-head CNN, AdamW, MGDA-LN | 0.605 [0.591, 0.618] | 0.793 [0.762, 0.824] | 0.540 [0.527, 0.554] | 0.373 [0.361, 0.385] | 0.507 [0.489, 0.524] |
| six-head CNN, AdamW, MGDA-LGN | 0.685 [0.674, 0.696] | 0.664 [0.641, 0.684] | 0.693 [0.681, 0.705] | 0.427 [0.415, 0.440] | 0.520 [0.505, 0.534] |
| six-head CNN, AdamW, SVD-PGA | 0.657 [0.642, 0.673] | 0.602 [0.570, 0.629] | 0.677 [0.659, 0.694] | 0.391 [0.374, 0.409] | 0.474 [0.453, 0.494] |
| six-head CNN, AdamW, OSNMF-PGA | 0.651 [0.634, 0.669] | 0.809 [0.773, 0.844] | 0.597 [0.577, 0.617] | 0.409 [0.394, 0.426] | 0.543 [0.523, 0.563] |
| six-head CNN, AdamW, UPGrad | 0.684 [0.671, 0.697] | 0.738 [0.707, 0.770] | 0.666 [0.652, 0.679] | 0.432 [0.418, 0.447] | 0.545 [0.526, 0.564] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 179 | 77 | 316 | 426 |
| six-head CNN, AdamW, MGDA | 126 | 130 | 195 | 547 |
| six-head CNN, AdamW, MGDA-GN | 177 | 79 | 255 | 487 |
| six-head CNN, AdamW, MGDA-LN | 203 | 53 | 341 | 401 |
| six-head CNN, AdamW, MGDA-LGN | 170 | 86 | 228 | 514 |
| six-head CNN, AdamW, SVD-PGA | 154 | 102 | 240 | 502 |
| six-head CNN, AdamW, OSNMF-PGA | 207 | 49 | 299 | 443 |
| six-head CNN, AdamW, UPGrad | 189 | 67 | 248 | 494 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.670 [0.657, 0.684] | 0.634 [0.617, 0.651] | 0.734 [0.712, 0.759] | 0.808 [0.794, 0.822] | 0.711 [0.697, 0.724] |
| six-head CNN, AdamW, MGDA | 0.674 [0.660, 0.687] | 0.653 [0.636, 0.669] | 0.712 [0.690, 0.737] | 0.800 [0.787, 0.814] | 0.719 [0.706, 0.731] |
| six-head CNN, AdamW, MGDA-GN | 0.683 [0.666, 0.700] | 0.717 [0.697, 0.739] | 0.623 [0.596, 0.651] | 0.771 [0.757, 0.785] | 0.743 [0.728, 0.759] |
| six-head CNN, AdamW, MGDA-LN | 0.664 [0.650, 0.678] | 0.612 [0.595, 0.630] | 0.756 [0.734, 0.778] | 0.816 [0.802, 0.831] | 0.700 [0.685, 0.714] |
| six-head CNN, AdamW, MGDA-LGN | 0.636 [0.620, 0.652] | 0.557 [0.537, 0.576] | 0.776 [0.753, 0.801] | 0.814 [0.797, 0.832] | 0.662 [0.645, 0.678] |
| six-head CNN, AdamW, SVD-PGA | 0.660 [0.641, 0.679] | 0.642 [0.617, 0.664] | 0.693 [0.662, 0.723] | 0.787 [0.769, 0.805] | 0.707 [0.688, 0.725] |
| six-head CNN, AdamW, OSNMF-PGA | 0.691 [0.675, 0.706] | 0.700 [0.681, 0.719] | 0.676 [0.648, 0.704] | 0.792 [0.777, 0.806] | 0.743 [0.729, 0.757] |
| six-head CNN, AdamW, UPGrad | 0.679 [0.662, 0.694] | 0.636 [0.615, 0.655] | 0.756 [0.729, 0.781] | 0.822 [0.805, 0.838] | 0.717 [0.700, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 404 | 233 | 96 | 265 |
| six-head CNN, AdamW, MGDA | 416 | 221 | 104 | 257 |
| six-head CNN, AdamW, MGDA-GN | 457 | 180 | 136 | 225 |
| six-head CNN, AdamW, MGDA-LN | 390 | 247 | 88 | 273 |
| six-head CNN, AdamW, MGDA-LGN | 355 | 282 | 81 | 280 |
| six-head CNN, AdamW, SVD-PGA | 409 | 228 | 111 | 250 |
| six-head CNN, AdamW, OSNMF-PGA | 446 | 191 | 117 | 244 |
| six-head CNN, AdamW, UPGrad | 405 | 232 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.575 [0.557, 0.592] | 0.417 [0.389, 0.442] | 0.753 [0.730, 0.776] | 0.655 [0.628, 0.680] | 0.509 [0.483, 0.533] |
| six-head CNN, AdamW, MGDA | 0.580 [0.563, 0.598] | 0.447 [0.422, 0.472] | 0.730 [0.705, 0.753] | 0.651 [0.626, 0.674] | 0.530 [0.506, 0.552] |
| six-head CNN, AdamW, MGDA-GN | 0.594 [0.572, 0.616] | 0.556 [0.523, 0.591] | 0.636 [0.608, 0.662] | 0.632 [0.610, 0.654] | 0.591 [0.566, 0.619] |
| six-head CNN, AdamW, MGDA-LN | 0.566 [0.547, 0.583] | 0.381 [0.354, 0.407] | 0.773 [0.750, 0.795] | 0.654 [0.626, 0.682] | 0.482 [0.454, 0.507] |
| six-head CNN, AdamW, MGDA-LGN | 0.533 [0.513, 0.552] | 0.306 [0.275, 0.336] | 0.790 [0.764, 0.815] | 0.621 [0.583, 0.656] | 0.409 [0.377, 0.441] |
| six-head CNN, AdamW, SVD-PGA | 0.579 [0.555, 0.602] | 0.462 [0.427, 0.495] | 0.710 [0.679, 0.741] | 0.642 [0.611, 0.672] | 0.537 [0.506, 0.566] |
| six-head CNN, AdamW, OSNMF-PGA | 0.604 [0.584, 0.624] | 0.525 [0.495, 0.553] | 0.693 [0.665, 0.722] | 0.658 [0.635, 0.683] | 0.584 [0.558, 0.608] |
| six-head CNN, AdamW, UPGrad | 0.591 [0.570, 0.612] | 0.429 [0.399, 0.460] | 0.773 [0.744, 0.798] | 0.680 [0.649, 0.711] | 0.526 [0.496, 0.555] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 165 | 231 | 87 | 265 |
| six-head CNN, AdamW, MGDA | 177 | 219 | 95 | 257 |
| six-head CNN, AdamW, MGDA-GN | 220 | 176 | 128 | 224 |
| six-head CNN, AdamW, MGDA-LN | 151 | 245 | 80 | 272 |
| six-head CNN, AdamW, MGDA-LGN | 121 | 275 | 74 | 278 |
| six-head CNN, AdamW, SVD-PGA | 183 | 213 | 102 | 250 |
| six-head CNN, AdamW, OSNMF-PGA | 208 | 188 | 108 | 244 |
| six-head CNN, AdamW, UPGrad | 170 | 226 | 80 | 272 |
