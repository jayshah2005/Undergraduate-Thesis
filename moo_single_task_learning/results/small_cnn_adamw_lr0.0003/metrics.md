# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.888 [0.874, 0.901] |
| six-head CNN, AdamW, MGDA | 0.879 [0.864, 0.893] |
| six-head CNN, AdamW, MGDA-GN | 0.821 [0.805, 0.836] |
| six-head CNN, AdamW, MGDA-LN | 0.901 [0.889, 0.913] |
| six-head CNN, AdamW, MGDA-LGN | 0.874 [0.860, 0.888] |
| six-head CNN, AdamW, SVD-PGA | 0.894 [0.880, 0.907] |
| six-head CNN, AdamW, OSNMF-PGA | 0.873 [0.862, 0.884] |
| six-head CNN, AdamW, UPGrad | 0.876 [0.864, 0.889] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.931 | 0.979 |
| six-head CNN, AdamW, LS | Cab Franc | 0.840 | 0.820 |
| six-head CNN, AdamW, LS | Chardonnay | 0.952 | 0.960 |
| six-head CNN, AdamW, LS | Vidal | 0.828 | 0.802 |
| six-head CNN, AdamW, MGDA | Baco | 0.867 | 0.986 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.768 | 0.955 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.992 | 0.808 |
| six-head CNN, AdamW, MGDA | Vidal | 0.888 | 0.816 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.952 | 0.948 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.708 | 0.725 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.948 | 0.933 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.676 | 0.673 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.931 | 0.928 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.928 | 0.817 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.984 | 0.935 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.760 | 0.941 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.935 | 0.924 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.784 | 0.831 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.992 | 0.936 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.784 | 0.797 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.952 | 0.975 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.788 | 0.891 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.924 | 0.947 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.912 | 0.784 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.927 | 0.935 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.780 | 0.844 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.992 | 0.870 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.792 | 0.839 |
| six-head CNN, AdamW, UPGrad | Baco | 0.899 | 0.851 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.872 | 0.852 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.956 | 0.905 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.776 | 0.898 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 231 | 0 | 9 | 8 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 210 | 0 | 40 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 9 | 238 | 3 |
| six-head CNN, AdamW, LS | Vidal | 5 | 37 | 1 | 207 |
| six-head CNN, AdamW, MGDA | Baco | 215 | 0 | 25 | 8 |
| six-head CNN, AdamW, MGDA | Cab Franc | 1 | 192 | 16 | 41 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 1 | 248 | 1 |
| six-head CNN, AdamW, MGDA | Vidal | 2 | 8 | 18 | 222 |
| six-head CNN, AdamW, MGDA-GN | Baco | 236 | 0 | 10 | 2 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 3 | 177 | 1 | 69 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 2 | 237 | 11 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 10 | 65 | 6 | 169 |
| six-head CNN, AdamW, MGDA-LN | Baco | 231 | 2 | 10 | 5 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 6 | 232 | 6 | 6 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 2 | 1 | 246 | 1 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 10 | 49 | 1 | 190 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 232 | 1 | 14 | 1 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 4 | 196 | 3 | 47 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 0 | 248 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 15 | 39 | 0 | 196 |
| six-head CNN, AdamW, SVD-PGA | Baco | 236 | 1 | 11 | 0 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 3 | 197 | 0 | 50 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 1 | 5 | 231 | 13 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 2 | 18 | 2 | 228 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 230 | 0 | 14 | 4 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 4 | 195 | 17 | 34 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 1 | 1 | 248 | 0 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 11 | 35 | 6 | 198 |
| six-head CNN, AdamW, UPGrad | Baco | 223 | 1 | 24 | 0 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 13 | 218 | 0 | 19 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 8 | 0 | 239 | 3 |
| six-head CNN, AdamW, UPGrad | Vidal | 18 | 37 | 1 | 194 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.607 [0.596, 0.618] | 0.686 [0.675, 0.698] | 0.566 [0.552, 0.582] | 0.450 [0.440, 0.460] | 0.543 [0.534, 0.553] |
| six-head CNN, AdamW, MGDA | 0.516 [0.500, 0.532] | 0.765 [0.741, 0.788] | 0.387 [0.367, 0.408] | 0.392 [0.382, 0.403] | 0.519 [0.505, 0.532] |
| six-head CNN, AdamW, MGDA-GN | 0.604 [0.590, 0.620] | 0.612 [0.580, 0.643] | 0.600 [0.584, 0.617] | 0.442 [0.425, 0.458] | 0.513 [0.491, 0.534] |
| six-head CNN, AdamW, MGDA-LN | 0.603 [0.588, 0.618] | 0.784 [0.757, 0.816] | 0.509 [0.493, 0.525] | 0.452 [0.440, 0.465] | 0.574 [0.557, 0.591] |
| six-head CNN, AdamW, MGDA-LGN | 0.595 [0.576, 0.614] | 0.718 [0.686, 0.745] | 0.531 [0.509, 0.554] | 0.442 [0.426, 0.459] | 0.547 [0.528, 0.567] |
| six-head CNN, AdamW, SVD-PGA | 0.606 [0.586, 0.626] | 0.592 [0.557, 0.627] | 0.613 [0.588, 0.639] | 0.442 [0.420, 0.463] | 0.506 [0.481, 0.530] |
| six-head CNN, AdamW, OSNMF-PGA | 0.623 [0.603, 0.642] | 0.635 [0.604, 0.667] | 0.617 [0.592, 0.641] | 0.462 [0.442, 0.481] | 0.535 [0.513, 0.556] |
| six-head CNN, AdamW, UPGrad | 0.548 [0.537, 0.559] | 0.780 [0.757, 0.804] | 0.428 [0.416, 0.440] | 0.414 [0.405, 0.422] | 0.541 [0.528, 0.553] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 175 | 80 | 214 | 279 |
| six-head CNN, AdamW, MGDA | 195 | 60 | 302 | 191 |
| six-head CNN, AdamW, MGDA-GN | 156 | 99 | 197 | 296 |
| six-head CNN, AdamW, MGDA-LN | 200 | 55 | 242 | 251 |
| six-head CNN, AdamW, MGDA-LGN | 183 | 72 | 231 | 262 |
| six-head CNN, AdamW, SVD-PGA | 151 | 104 | 191 | 302 |
| six-head CNN, AdamW, OSNMF-PGA | 162 | 93 | 189 | 304 |
| six-head CNN, AdamW, UPGrad | 199 | 56 | 282 | 211 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.700 [0.691, 0.709] | 0.684 [0.672, 0.695] | 0.706 [0.695, 0.718] | 0.445 [0.435, 0.456] | 0.539 [0.529, 0.549] |
| six-head CNN, AdamW, MGDA | 0.580 [0.565, 0.594] | 0.762 [0.738, 0.785] | 0.518 [0.500, 0.535] | 0.353 [0.342, 0.363] | 0.482 [0.468, 0.495] |
| six-head CNN, AdamW, MGDA-GN | 0.701 [0.689, 0.714] | 0.609 [0.574, 0.641] | 0.733 [0.722, 0.745] | 0.441 [0.424, 0.459] | 0.511 [0.489, 0.534] |
| six-head CNN, AdamW, MGDA-LN | 0.691 [0.678, 0.702] | 0.781 [0.754, 0.809] | 0.660 [0.648, 0.674] | 0.442 [0.429, 0.455] | 0.565 [0.549, 0.581] |
| six-head CNN, AdamW, MGDA-LGN | 0.678 [0.664, 0.693] | 0.715 [0.684, 0.746] | 0.666 [0.650, 0.682] | 0.425 [0.409, 0.441] | 0.533 [0.514, 0.552] |
| six-head CNN, AdamW, SVD-PGA | 0.664 [0.648, 0.681] | 0.590 [0.551, 0.625] | 0.690 [0.671, 0.709] | 0.396 [0.375, 0.417] | 0.474 [0.449, 0.498] |
| six-head CNN, AdamW, OSNMF-PGA | 0.711 [0.697, 0.725] | 0.633 [0.602, 0.664] | 0.739 [0.722, 0.756] | 0.455 [0.436, 0.475] | 0.529 [0.508, 0.552] |
| six-head CNN, AdamW, UPGrad | 0.614 [0.605, 0.623] | 0.777 [0.754, 0.801] | 0.558 [0.550, 0.567] | 0.378 [0.369, 0.386] | 0.508 [0.495, 0.521] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 175 | 81 | 218 | 524 |
| six-head CNN, AdamW, MGDA | 195 | 61 | 358 | 384 |
| six-head CNN, AdamW, MGDA-GN | 156 | 100 | 198 | 544 |
| six-head CNN, AdamW, MGDA-LN | 200 | 56 | 252 | 490 |
| six-head CNN, AdamW, MGDA-LGN | 183 | 73 | 248 | 494 |
| six-head CNN, AdamW, SVD-PGA | 151 | 105 | 230 | 512 |
| six-head CNN, AdamW, OSNMF-PGA | 162 | 94 | 194 | 548 |
| six-head CNN, AdamW, UPGrad | 199 | 57 | 328 | 414 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.671 [0.656, 0.685] | 0.619 [0.601, 0.636] | 0.765 [0.740, 0.789] | 0.823 [0.807, 0.838] | 0.706 [0.692, 0.720] |
| six-head CNN, AdamW, MGDA | 0.664 [0.649, 0.678] | 0.614 [0.595, 0.631] | 0.753 [0.731, 0.776] | 0.815 [0.800, 0.830] | 0.700 [0.684, 0.715] |
| six-head CNN, AdamW, MGDA-GN | 0.676 [0.662, 0.690] | 0.622 [0.604, 0.639] | 0.773 [0.753, 0.795] | 0.828 [0.815, 0.843] | 0.710 [0.696, 0.724] |
| six-head CNN, AdamW, MGDA-LN | 0.656 [0.639, 0.672] | 0.589 [0.567, 0.609] | 0.776 [0.751, 0.801] | 0.822 [0.806, 0.839] | 0.686 [0.668, 0.702] |
| six-head CNN, AdamW, MGDA-LGN | 0.664 [0.651, 0.678] | 0.611 [0.593, 0.628] | 0.759 [0.737, 0.781] | 0.817 [0.803, 0.832] | 0.699 [0.685, 0.713] |
| six-head CNN, AdamW, SVD-PGA | 0.672 [0.657, 0.687] | 0.622 [0.601, 0.641] | 0.762 [0.740, 0.781] | 0.822 [0.808, 0.836] | 0.708 [0.692, 0.723] |
| six-head CNN, AdamW, OSNMF-PGA | 0.703 [0.691, 0.716] | 0.757 [0.741, 0.772] | 0.609 [0.587, 0.634] | 0.774 [0.763, 0.785] | 0.765 [0.755, 0.776] |
| six-head CNN, AdamW, UPGrad | 0.678 [0.664, 0.691] | 0.653 [0.636, 0.669] | 0.723 [0.701, 0.745] | 0.806 [0.793, 0.819] | 0.722 [0.708, 0.734] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 394 | 243 | 85 | 276 |
| six-head CNN, AdamW, MGDA | 391 | 246 | 89 | 272 |
| six-head CNN, AdamW, MGDA-GN | 396 | 241 | 82 | 279 |
| six-head CNN, AdamW, MGDA-LN | 375 | 262 | 81 | 280 |
| six-head CNN, AdamW, MGDA-LGN | 389 | 248 | 87 | 274 |
| six-head CNN, AdamW, SVD-PGA | 396 | 241 | 86 | 275 |
| six-head CNN, AdamW, OSNMF-PGA | 482 | 155 | 141 | 220 |
| six-head CNN, AdamW, UPGrad | 416 | 221 | 100 | 261 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.574 [0.555, 0.592] | 0.386 [0.359, 0.414] | 0.784 [0.759, 0.810] | 0.668 [0.639, 0.699] | 0.490 [0.462, 0.517] |
| six-head CNN, AdamW, MGDA | 0.588 [0.571, 0.606] | 0.427 [0.402, 0.452] | 0.770 [0.750, 0.793] | 0.676 [0.653, 0.702] | 0.523 [0.500, 0.547] |
| six-head CNN, AdamW, MGDA-GN | 0.582 [0.563, 0.599] | 0.396 [0.369, 0.424] | 0.790 [0.767, 0.810] | 0.680 [0.653, 0.706] | 0.501 [0.473, 0.527] |
| six-head CNN, AdamW, MGDA-LN | 0.566 [0.544, 0.587] | 0.361 [0.331, 0.394] | 0.795 [0.767, 0.818] | 0.665 [0.631, 0.699] | 0.468 [0.435, 0.501] |
| six-head CNN, AdamW, MGDA-LGN | 0.570 [0.552, 0.587] | 0.386 [0.359, 0.412] | 0.776 [0.753, 0.798] | 0.659 [0.633, 0.687] | 0.487 [0.461, 0.513] |
| six-head CNN, AdamW, SVD-PGA | 0.579 [0.560, 0.598] | 0.402 [0.371, 0.429] | 0.778 [0.756, 0.801] | 0.671 [0.645, 0.698] | 0.502 [0.473, 0.530] |
| six-head CNN, AdamW, OSNMF-PGA | 0.619 [0.603, 0.635] | 0.614 [0.591, 0.636] | 0.625 [0.599, 0.648] | 0.648 [0.632, 0.666] | 0.630 [0.613, 0.648] |
| six-head CNN, AdamW, UPGrad | 0.588 [0.571, 0.606] | 0.455 [0.429, 0.480] | 0.739 [0.716, 0.761] | 0.662 [0.638, 0.686] | 0.539 [0.515, 0.562] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 153 | 243 | 76 | 276 |
| six-head CNN, AdamW, MGDA | 169 | 227 | 81 | 271 |
| six-head CNN, AdamW, MGDA-GN | 157 | 239 | 74 | 278 |
| six-head CNN, AdamW, MGDA-LN | 143 | 253 | 72 | 280 |
| six-head CNN, AdamW, MGDA-LGN | 153 | 243 | 79 | 273 |
| six-head CNN, AdamW, SVD-PGA | 159 | 237 | 78 | 274 |
| six-head CNN, AdamW, OSNMF-PGA | 243 | 153 | 132 | 220 |
| six-head CNN, AdamW, UPGrad | 180 | 216 | 92 | 260 |
