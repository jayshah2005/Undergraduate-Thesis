# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.559 [0.544, 0.575] |
| six-head CNN, SGD, MGDA | 0.834 [0.815, 0.851] |
| six-head CNN, SGD, MGDA-GN | 0.726 [0.710, 0.741] |
| six-head CNN, SGD, MGDA-LN | 0.793 [0.775, 0.811] |
| six-head CNN, SGD, MGDA-LGN | 0.743 [0.725, 0.763] |
| six-head CNN, SGD, SVD-PGA | 0.796 [0.776, 0.815] |
| six-head CNN, SGD, OSNMF-PGA | 0.793 [0.773, 0.813] |
| six-head CNN, SGD, UPGrad | 0.774 [0.756, 0.792] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.645 | 0.727 |
| six-head CNN, SGD, LS | Cab Franc | 0.560 | 0.500 |
| six-head CNN, SGD, LS | Chardonnay | 0.760 | 0.754 |
| six-head CNN, SGD, LS | Vidal | 0.272 | 0.276 |
| six-head CNN, SGD, MGDA | Baco | 0.923 | 0.954 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.720 | 0.793 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.928 | 0.959 |
| six-head CNN, SGD, MGDA | Vidal | 0.764 | 0.661 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.815 | 0.971 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.728 | 0.607 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.924 | 0.837 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.440 | 0.514 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.867 | 0.853 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.640 | 0.899 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.920 | 0.881 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.744 | 0.606 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.831 | 0.892 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.604 | 0.848 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.840 | 0.843 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.700 | 0.515 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.895 | 0.933 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.704 | 0.822 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.912 | 0.854 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.672 | 0.602 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.899 | 0.838 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.648 | 0.806 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.976 | 0.868 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.648 | 0.648 |
| six-head CNN, SGD, UPGrad | Baco | 0.827 | 0.827 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.692 | 0.776 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.920 | 0.906 |
| six-head CNN, SGD, UPGrad | Vidal | 0.656 | 0.601 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 160 | 4 | 0 | 84 |
| six-head CNN, SGD, LS | Cab Franc | 11 | 140 | 46 | 53 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 19 | 190 | 41 |
| six-head CNN, SGD, LS | Vidal | 49 | 117 | 16 | 68 |
| six-head CNN, SGD, MGDA | Baco | 229 | 0 | 1 | 18 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 180 | 6 | 64 |
| six-head CNN, SGD, MGDA | Chardonnay | 2 | 0 | 232 | 16 |
| six-head CNN, SGD, MGDA | Vidal | 9 | 47 | 3 | 191 |
| six-head CNN, SGD, MGDA-GN | Baco | 202 | 1 | 2 | 43 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 182 | 24 | 44 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 2 | 231 | 17 |
| six-head CNN, SGD, MGDA-GN | Vidal | 6 | 115 | 19 | 110 |
| six-head CNN, SGD, MGDA-LN | Baco | 215 | 0 | 0 | 33 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 160 | 17 | 73 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 4 | 1 | 230 | 15 |
| six-head CNN, SGD, MGDA-LN | Vidal | 33 | 17 | 14 | 186 |
| six-head CNN, SGD, MGDA-LGN | Baco | 206 | 0 | 0 | 42 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 7 | 151 | 6 | 86 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 3 | 0 | 210 | 37 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 15 | 27 | 33 | 175 |
| six-head CNN, SGD, SVD-PGA | Baco | 222 | 0 | 4 | 22 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 176 | 3 | 71 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 4 | 228 | 18 |
| six-head CNN, SGD, SVD-PGA | Vidal | 16 | 34 | 32 | 168 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 223 | 0 | 1 | 24 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 12 | 162 | 18 | 58 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 31 | 39 | 18 | 162 |
| six-head CNN, SGD, UPGrad | Baco | 205 | 0 | 9 | 34 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 173 | 10 | 67 |
| six-head CNN, SGD, UPGrad | Chardonnay | 3 | 9 | 230 | 8 |
| six-head CNN, SGD, UPGrad | Vidal | 40 | 41 | 5 | 164 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.503 [0.493, 0.511] | 0.698 [0.686, 0.710] | 0.402 [0.389, 0.414] | 0.376 [0.370, 0.382] | 0.489 [0.482, 0.496] |
| six-head CNN, SGD, MGDA | 0.600 [0.586, 0.614] | 0.510 [0.482, 0.533] | 0.647 [0.631, 0.663] | 0.428 [0.410, 0.444] | 0.465 [0.446, 0.484] |
| six-head CNN, SGD, MGDA-GN | 0.520 [0.505, 0.535] | 0.667 [0.639, 0.690] | 0.444 [0.428, 0.462] | 0.383 [0.371, 0.394] | 0.486 [0.471, 0.501] |
| six-head CNN, SGD, MGDA-LN | 0.559 [0.543, 0.576] | 0.620 [0.592, 0.643] | 0.527 [0.507, 0.550] | 0.404 [0.389, 0.419] | 0.489 [0.472, 0.506] |
| six-head CNN, SGD, MGDA-LGN | 0.654 [0.638, 0.668] | 0.537 [0.518, 0.561] | 0.714 [0.694, 0.734] | 0.493 [0.472, 0.513] | 0.514 [0.495, 0.532] |
| six-head CNN, SGD, SVD-PGA | 0.612 [0.598, 0.627] | 0.631 [0.608, 0.655] | 0.602 [0.584, 0.621] | 0.451 [0.436, 0.465] | 0.526 [0.509, 0.542] |
| six-head CNN, SGD, OSNMF-PGA | 0.528 [0.515, 0.543] | 0.698 [0.675, 0.722] | 0.440 [0.424, 0.456] | 0.392 [0.382, 0.403] | 0.502 [0.489, 0.516] |
| six-head CNN, SGD, UPGrad | 0.580 [0.563, 0.598] | 0.659 [0.627, 0.690] | 0.540 [0.519, 0.562] | 0.425 [0.409, 0.441] | 0.517 [0.498, 0.537] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 77 | 295 | 198 |
| six-head CNN, SGD, MGDA | 130 | 125 | 174 | 319 |
| six-head CNN, SGD, MGDA-GN | 170 | 85 | 274 | 219 |
| six-head CNN, SGD, MGDA-LN | 158 | 97 | 233 | 260 |
| six-head CNN, SGD, MGDA-LGN | 137 | 118 | 141 | 352 |
| six-head CNN, SGD, SVD-PGA | 161 | 94 | 196 | 297 |
| six-head CNN, SGD, OSNMF-PGA | 178 | 77 | 276 | 217 |
| six-head CNN, SGD, UPGrad | 168 | 87 | 227 | 266 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.476 [0.469, 0.482] | 0.695 [0.684, 0.707] | 0.400 [0.392, 0.408] | 0.286 [0.281, 0.290] | 0.405 [0.399, 0.410] |
| six-head CNN, SGD, MGDA | 0.676 [0.664, 0.689] | 0.508 [0.480, 0.531] | 0.735 [0.720, 0.749] | 0.398 [0.380, 0.415] | 0.446 [0.427, 0.465] |
| six-head CNN, SGD, MGDA-GN | 0.623 [0.609, 0.635] | 0.664 [0.637, 0.688] | 0.609 [0.593, 0.624] | 0.370 [0.356, 0.382] | 0.475 [0.458, 0.490] |
| six-head CNN, SGD, MGDA-LN | 0.630 [0.614, 0.646] | 0.617 [0.590, 0.641] | 0.635 [0.616, 0.654] | 0.368 [0.353, 0.384] | 0.461 [0.443, 0.479] |
| six-head CNN, SGD, MGDA-LGN | 0.641 [0.626, 0.656] | 0.535 [0.512, 0.555] | 0.678 [0.659, 0.697] | 0.364 [0.349, 0.381] | 0.434 [0.417, 0.450] |
| six-head CNN, SGD, SVD-PGA | 0.685 [0.672, 0.698] | 0.629 [0.605, 0.652] | 0.705 [0.689, 0.721] | 0.424 [0.408, 0.440] | 0.506 [0.489, 0.523] |
| six-head CNN, SGD, OSNMF-PGA | 0.607 [0.595, 0.619] | 0.695 [0.672, 0.719] | 0.577 [0.562, 0.592] | 0.362 [0.351, 0.372] | 0.476 [0.462, 0.489] |
| six-head CNN, SGD, UPGrad | 0.662 [0.646, 0.677] | 0.656 [0.625, 0.688] | 0.664 [0.646, 0.682] | 0.403 [0.385, 0.420] | 0.499 [0.479, 0.519] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 78 | 445 | 297 |
| six-head CNN, SGD, MGDA | 130 | 126 | 197 | 545 |
| six-head CNN, SGD, MGDA-GN | 170 | 86 | 290 | 452 |
| six-head CNN, SGD, MGDA-LN | 158 | 98 | 271 | 471 |
| six-head CNN, SGD, MGDA-LGN | 137 | 119 | 239 | 503 |
| six-head CNN, SGD, SVD-PGA | 161 | 95 | 219 | 523 |
| six-head CNN, SGD, OSNMF-PGA | 178 | 78 | 314 | 428 |
| six-head CNN, SGD, UPGrad | 168 | 88 | 249 | 493 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.553 [0.539, 0.567] | 0.553 [0.532, 0.571] | 0.554 [0.535, 0.573] | 0.686 [0.674, 0.698] | 0.612 [0.596, 0.627] |
| six-head CNN, SGD, MGDA | 0.660 [0.644, 0.675] | 0.625 [0.604, 0.644] | 0.723 [0.698, 0.748] | 0.799 [0.784, 0.815] | 0.701 [0.686, 0.716] |
| six-head CNN, SGD, MGDA-GN | 0.669 [0.655, 0.682] | 0.644 [0.628, 0.658] | 0.715 [0.690, 0.740] | 0.799 [0.784, 0.814] | 0.713 [0.701, 0.725] |
| six-head CNN, SGD, MGDA-LN | 0.615 [0.600, 0.629] | 0.520 [0.498, 0.540] | 0.784 [0.767, 0.801] | 0.809 [0.796, 0.822] | 0.633 [0.614, 0.650] |
| six-head CNN, SGD, MGDA-LGN | 0.668 [0.653, 0.681] | 0.661 [0.644, 0.678] | 0.681 [0.659, 0.704] | 0.785 [0.772, 0.798] | 0.718 [0.704, 0.730] |
| six-head CNN, SGD, SVD-PGA | 0.642 [0.625, 0.659] | 0.578 [0.556, 0.600] | 0.756 [0.729, 0.784] | 0.807 [0.789, 0.825] | 0.673 [0.655, 0.692] |
| six-head CNN, SGD, OSNMF-PGA | 0.672 [0.656, 0.688] | 0.659 [0.639, 0.678] | 0.695 [0.673, 0.720] | 0.792 [0.779, 0.806] | 0.720 [0.704, 0.735] |
| six-head CNN, SGD, UPGrad | 0.667 [0.653, 0.681] | 0.666 [0.650, 0.681] | 0.670 [0.645, 0.695] | 0.781 [0.768, 0.794] | 0.719 [0.706, 0.731] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 352 | 285 | 161 | 200 |
| six-head CNN, SGD, MGDA | 398 | 239 | 100 | 261 |
| six-head CNN, SGD, MGDA-GN | 410 | 227 | 103 | 258 |
| six-head CNN, SGD, MGDA-LN | 331 | 306 | 78 | 283 |
| six-head CNN, SGD, MGDA-LGN | 421 | 216 | 115 | 246 |
| six-head CNN, SGD, SVD-PGA | 368 | 269 | 88 | 273 |
| six-head CNN, SGD, OSNMF-PGA | 420 | 217 | 110 | 251 |
| six-head CNN, SGD, UPGrad | 424 | 213 | 119 | 242 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.509 [0.495, 0.524] | 0.470 [0.447, 0.492] | 0.554 [0.534, 0.574] | 0.542 [0.526, 0.558] | 0.503 [0.485, 0.522] |
| six-head CNN, SGD, MGDA | 0.571 [0.551, 0.591] | 0.422 [0.394, 0.449] | 0.739 [0.713, 0.767] | 0.645 [0.617, 0.675] | 0.510 [0.484, 0.536] |
| six-head CNN, SGD, MGDA-GN | 0.582 [0.566, 0.598] | 0.449 [0.429, 0.470] | 0.730 [0.705, 0.756] | 0.652 [0.628, 0.677] | 0.532 [0.514, 0.551] |
| six-head CNN, SGD, MGDA-LN | 0.539 [0.524, 0.553] | 0.308 [0.283, 0.333] | 0.798 [0.781, 0.815] | 0.632 [0.605, 0.657] | 0.414 [0.388, 0.440] |
| six-head CNN, SGD, MGDA-LGN | 0.582 [0.564, 0.598] | 0.480 [0.457, 0.505] | 0.696 [0.670, 0.719] | 0.640 [0.617, 0.661] | 0.548 [0.528, 0.569] |
| six-head CNN, SGD, SVD-PGA | 0.548 [0.527, 0.568] | 0.348 [0.318, 0.379] | 0.773 [0.744, 0.801] | 0.633 [0.596, 0.667] | 0.450 [0.418, 0.479] |
| six-head CNN, SGD, OSNMF-PGA | 0.586 [0.567, 0.604] | 0.477 [0.449, 0.505] | 0.707 [0.682, 0.733] | 0.647 [0.625, 0.671] | 0.549 [0.525, 0.573] |
| six-head CNN, SGD, UPGrad | 0.572 [0.553, 0.590] | 0.472 [0.447, 0.495] | 0.685 [0.659, 0.710] | 0.628 [0.603, 0.649] | 0.539 [0.517, 0.560] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 186 | 210 | 157 | 195 |
| six-head CNN, SGD, MGDA | 167 | 229 | 92 | 260 |
| six-head CNN, SGD, MGDA-GN | 178 | 218 | 95 | 257 |
| six-head CNN, SGD, MGDA-LN | 122 | 274 | 71 | 281 |
| six-head CNN, SGD, MGDA-LGN | 190 | 206 | 107 | 245 |
| six-head CNN, SGD, SVD-PGA | 138 | 258 | 80 | 272 |
| six-head CNN, SGD, OSNMF-PGA | 189 | 207 | 103 | 249 |
| six-head CNN, SGD, UPGrad | 187 | 209 | 111 | 241 |
