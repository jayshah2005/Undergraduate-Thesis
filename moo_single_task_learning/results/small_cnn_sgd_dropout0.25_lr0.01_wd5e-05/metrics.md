# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.869 [0.855, 0.883] |
| six-head CNN, SGD, MGDA | 0.870 [0.854, 0.885] |
| six-head CNN, SGD, MGDA-GN | 0.853 [0.837, 0.869] |
| six-head CNN, SGD, MGDA-LN | 0.852 [0.836, 0.868] |
| six-head CNN, SGD, MGDA-LGN | 0.868 [0.855, 0.880] |
| six-head CNN, SGD, SVD-PGA | 0.876 [0.863, 0.888] |
| six-head CNN, SGD, OSNMF-PGA | 0.878 [0.867, 0.889] |
| six-head CNN, SGD, UPGrad | 0.887 [0.875, 0.899] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.948 | 0.925 |
| six-head CNN, SGD, LS | Cab Franc | 0.780 | 0.844 |
| six-head CNN, SGD, LS | Chardonnay | 0.968 | 0.964 |
| six-head CNN, SGD, LS | Vidal | 0.780 | 0.744 |
| six-head CNN, SGD, MGDA | Baco | 0.948 | 0.996 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.828 | 0.770 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.960 | 0.945 |
| six-head CNN, SGD, MGDA | Vidal | 0.744 | 0.778 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.972 | 0.964 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.796 | 0.881 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.916 | 0.842 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.728 | 0.728 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.907 | 0.966 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.776 | 0.808 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.940 | 0.955 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.784 | 0.703 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.968 | 0.976 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.828 | 0.841 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.856 | 0.964 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.820 | 0.722 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.984 | 0.931 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.792 | 0.832 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.956 | 0.976 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.772 | 0.763 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.992 | 0.935 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.788 | 0.831 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.960 | 0.945 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.772 | 0.791 |
| six-head CNN, SGD, UPGrad | Baco | 0.915 | 0.991 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.856 | 0.811 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.976 | 0.968 |
| six-head CNN, SGD, UPGrad | Vidal | 0.800 | 0.791 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 235 | 0 | 5 | 8 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 195 | 3 | 52 |
| six-head CNN, SGD, LS | Chardonnay | 1 | 0 | 242 | 7 |
| six-head CNN, SGD, LS | Vidal | 18 | 36 | 1 | 195 |
| six-head CNN, SGD, MGDA | Baco | 235 | 1 | 4 | 8 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 207 | 8 | 35 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 61 | 2 | 186 |
| six-head CNN, SGD, MGDA-GN | Baco | 241 | 0 | 7 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 199 | 4 | 47 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 229 | 21 |
| six-head CNN, SGD, MGDA-GN | Vidal | 9 | 27 | 32 | 182 |
| six-head CNN, SGD, MGDA-LN | Baco | 225 | 0 | 5 | 18 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 194 | 5 | 51 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 1 | 235 | 14 |
| six-head CNN, SGD, MGDA-LN | Vidal | 8 | 45 | 1 | 196 |
| six-head CNN, SGD, MGDA-LGN | Baco | 240 | 0 | 8 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 207 | 0 | 43 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 214 | 36 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 6 | 39 | 0 | 205 |
| six-head CNN, SGD, SVD-PGA | Baco | 244 | 1 | 3 | 0 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 198 | 3 | 49 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, SVD-PGA | Vidal | 18 | 39 | 0 | 193 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 246 | 0 | 1 | 1 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 197 | 13 | 40 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 17 | 40 | 0 | 193 |
| six-head CNN, SGD, UPGrad | Baco | 227 | 0 | 6 | 15 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 214 | 2 | 34 |
| six-head CNN, SGD, UPGrad | Chardonnay | 1 | 1 | 244 | 4 |
| six-head CNN, SGD, UPGrad | Vidal | 1 | 49 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.594 [0.579, 0.610] | 0.816 [0.792, 0.839] | 0.479 [0.458, 0.501] | 0.447 [0.436, 0.459] | 0.578 [0.564, 0.592] |
| six-head CNN, SGD, MGDA | 0.552 [0.535, 0.568] | 0.486 [0.455, 0.518] | 0.586 [0.566, 0.609] | 0.378 [0.360, 0.396] | 0.425 [0.403, 0.446] |
| six-head CNN, SGD, MGDA-GN | 0.618 [0.603, 0.632] | 0.667 [0.647, 0.686] | 0.592 [0.572, 0.613] | 0.458 [0.444, 0.473] | 0.543 [0.528, 0.558] |
| six-head CNN, SGD, MGDA-LN | 0.594 [0.580, 0.607] | 0.678 [0.651, 0.706] | 0.550 [0.535, 0.564] | 0.438 [0.425, 0.451] | 0.532 [0.515, 0.549] |
| six-head CNN, SGD, MGDA-LGN | 0.596 [0.583, 0.610] | 0.663 [0.639, 0.686] | 0.562 [0.546, 0.578] | 0.439 [0.426, 0.452] | 0.528 [0.512, 0.543] |
| six-head CNN, SGD, SVD-PGA | 0.599 [0.587, 0.612] | 0.678 [0.659, 0.694] | 0.558 [0.542, 0.574] | 0.442 [0.431, 0.454] | 0.536 [0.523, 0.548] |
| six-head CNN, SGD, OSNMF-PGA | 0.628 [0.611, 0.646] | 0.588 [0.561, 0.616] | 0.649 [0.627, 0.671] | 0.464 [0.445, 0.484] | 0.519 [0.498, 0.539] |
| six-head CNN, SGD, UPGrad | 0.580 [0.570, 0.591] | 0.765 [0.745, 0.784] | 0.485 [0.473, 0.497] | 0.434 [0.426, 0.443] | 0.554 [0.542, 0.566] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 208 | 47 | 257 | 236 |
| six-head CNN, SGD, MGDA | 124 | 131 | 204 | 289 |
| six-head CNN, SGD, MGDA-GN | 170 | 85 | 201 | 292 |
| six-head CNN, SGD, MGDA-LN | 173 | 82 | 222 | 271 |
| six-head CNN, SGD, MGDA-LGN | 169 | 86 | 216 | 277 |
| six-head CNN, SGD, SVD-PGA | 173 | 82 | 218 | 275 |
| six-head CNN, SGD, OSNMF-PGA | 150 | 105 | 173 | 320 |
| six-head CNN, SGD, UPGrad | 195 | 60 | 254 | 239 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.657 [0.640, 0.672] | 0.812 [0.789, 0.836] | 0.604 [0.584, 0.623] | 0.414 [0.400, 0.428] | 0.549 [0.532, 0.564] |
| six-head CNN, SGD, MGDA | 0.640 [0.625, 0.654] | 0.484 [0.453, 0.512] | 0.694 [0.677, 0.712] | 0.353 [0.333, 0.372] | 0.409 [0.386, 0.430] |
| six-head CNN, SGD, MGDA-GN | 0.711 [0.700, 0.722] | 0.664 [0.645, 0.684] | 0.728 [0.716, 0.741] | 0.457 [0.443, 0.472] | 0.541 [0.526, 0.556] |
| six-head CNN, SGD, MGDA-LN | 0.673 [0.660, 0.685] | 0.676 [0.645, 0.707] | 0.673 [0.659, 0.687] | 0.416 [0.400, 0.430] | 0.515 [0.496, 0.532] |
| six-head CNN, SGD, MGDA-LGN | 0.686 [0.674, 0.698] | 0.660 [0.633, 0.684] | 0.695 [0.682, 0.709] | 0.428 [0.414, 0.443] | 0.519 [0.503, 0.535] |
| six-head CNN, SGD, SVD-PGA | 0.665 [0.654, 0.678] | 0.676 [0.660, 0.691] | 0.662 [0.648, 0.675] | 0.408 [0.397, 0.421] | 0.509 [0.497, 0.522] |
| six-head CNN, SGD, OSNMF-PGA | 0.698 [0.683, 0.713] | 0.586 [0.559, 0.613] | 0.737 [0.720, 0.755] | 0.435 [0.415, 0.455] | 0.499 [0.479, 0.521] |
| six-head CNN, SGD, UPGrad | 0.650 [0.638, 0.662] | 0.762 [0.738, 0.781] | 0.612 [0.597, 0.625] | 0.404 [0.392, 0.415] | 0.528 [0.514, 0.541] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 208 | 48 | 294 | 448 |
| six-head CNN, SGD, MGDA | 124 | 132 | 227 | 515 |
| six-head CNN, SGD, MGDA-GN | 170 | 86 | 202 | 540 |
| six-head CNN, SGD, MGDA-LN | 173 | 83 | 243 | 499 |
| six-head CNN, SGD, MGDA-LGN | 169 | 87 | 226 | 516 |
| six-head CNN, SGD, SVD-PGA | 173 | 83 | 251 | 491 |
| six-head CNN, SGD, OSNMF-PGA | 150 | 106 | 195 | 547 |
| six-head CNN, SGD, UPGrad | 195 | 61 | 288 | 454 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.684 [0.672, 0.695] | 0.681 [0.669, 0.695] | 0.690 [0.670, 0.709] | 0.795 [0.784, 0.805] | 0.734 [0.724, 0.744] |
| six-head CNN, SGD, MGDA | 0.689 [0.676, 0.702] | 0.733 [0.717, 0.749] | 0.612 [0.587, 0.637] | 0.769 [0.758, 0.781] | 0.751 [0.739, 0.762] |
| six-head CNN, SGD, MGDA-GN | 0.676 [0.664, 0.689] | 0.645 [0.630, 0.661] | 0.731 [0.709, 0.753] | 0.809 [0.797, 0.822] | 0.718 [0.706, 0.730] |
| six-head CNN, SGD, MGDA-LN | 0.685 [0.674, 0.696] | 0.636 [0.622, 0.648] | 0.773 [0.753, 0.792] | 0.832 [0.819, 0.844] | 0.721 [0.710, 0.731] |
| six-head CNN, SGD, MGDA-LGN | 0.652 [0.635, 0.670] | 0.609 [0.587, 0.631] | 0.729 [0.701, 0.759] | 0.798 [0.781, 0.817] | 0.691 [0.674, 0.708] |
| six-head CNN, SGD, SVD-PGA | 0.669 [0.654, 0.684] | 0.666 [0.648, 0.683] | 0.676 [0.648, 0.704] | 0.784 [0.768, 0.800] | 0.720 [0.706, 0.733] |
| six-head CNN, SGD, OSNMF-PGA | 0.673 [0.660, 0.686] | 0.597 [0.581, 0.612] | 0.809 [0.789, 0.828] | 0.846 [0.832, 0.860] | 0.700 [0.686, 0.713] |
| six-head CNN, SGD, UPGrad | 0.667 [0.653, 0.680] | 0.614 [0.597, 0.631] | 0.762 [0.740, 0.781] | 0.820 [0.805, 0.834] | 0.702 [0.688, 0.715] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 434 | 203 | 112 | 249 |
| six-head CNN, SGD, MGDA | 467 | 170 | 140 | 221 |
| six-head CNN, SGD, MGDA-GN | 411 | 226 | 97 | 264 |
| six-head CNN, SGD, MGDA-LN | 405 | 232 | 82 | 279 |
| six-head CNN, SGD, MGDA-LGN | 388 | 249 | 98 | 263 |
| six-head CNN, SGD, SVD-PGA | 424 | 213 | 117 | 244 |
| six-head CNN, SGD, OSNMF-PGA | 380 | 257 | 69 | 292 |
| six-head CNN, SGD, UPGrad | 391 | 246 | 86 | 275 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.592 [0.578, 0.607] | 0.490 [0.470, 0.510] | 0.707 [0.688, 0.727] | 0.653 [0.635, 0.671] | 0.560 [0.542, 0.578] |
| six-head CNN, SGD, MGDA | 0.600 [0.583, 0.618] | 0.576 [0.553, 0.601] | 0.628 [0.602, 0.653] | 0.635 [0.617, 0.653] | 0.604 [0.586, 0.623] |
| six-head CNN, SGD, MGDA-GN | 0.591 [0.576, 0.607] | 0.452 [0.429, 0.472] | 0.747 [0.724, 0.767] | 0.668 [0.647, 0.689] | 0.539 [0.518, 0.560] |
| six-head CNN, SGD, MGDA-LN | 0.603 [0.590, 0.616] | 0.437 [0.419, 0.452] | 0.790 [0.770, 0.810] | 0.700 [0.680, 0.723] | 0.538 [0.522, 0.554] |
| six-head CNN, SGD, MGDA-LGN | 0.566 [0.543, 0.587] | 0.407 [0.376, 0.437] | 0.744 [0.713, 0.773] | 0.641 [0.608, 0.673] | 0.498 [0.466, 0.526] |
| six-head CNN, SGD, SVD-PGA | 0.572 [0.553, 0.592] | 0.465 [0.439, 0.492] | 0.693 [0.665, 0.722] | 0.630 [0.606, 0.656] | 0.535 [0.512, 0.559] |
| six-head CNN, SGD, OSNMF-PGA | 0.579 [0.563, 0.595] | 0.356 [0.333, 0.381] | 0.830 [0.807, 0.847] | 0.701 [0.672, 0.729] | 0.472 [0.447, 0.499] |
| six-head CNN, SGD, UPGrad | 0.574 [0.557, 0.590] | 0.391 [0.369, 0.414] | 0.778 [0.756, 0.801] | 0.665 [0.639, 0.692] | 0.493 [0.470, 0.516] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 194 | 202 | 103 | 249 |
| six-head CNN, SGD, MGDA | 228 | 168 | 131 | 221 |
| six-head CNN, SGD, MGDA-GN | 179 | 217 | 89 | 263 |
| six-head CNN, SGD, MGDA-LN | 173 | 223 | 74 | 278 |
| six-head CNN, SGD, MGDA-LGN | 161 | 235 | 90 | 262 |
| six-head CNN, SGD, SVD-PGA | 184 | 212 | 108 | 244 |
| six-head CNN, SGD, OSNMF-PGA | 141 | 255 | 60 | 292 |
| six-head CNN, SGD, UPGrad | 155 | 241 | 78 | 274 |
