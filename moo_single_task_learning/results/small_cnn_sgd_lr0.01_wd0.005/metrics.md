# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.864 [0.850, 0.879] |
| six-head CNN, SGD, MGDA | 0.878 [0.862, 0.893] |
| six-head CNN, SGD, MGDA-GN | 0.888 [0.875, 0.900] |
| six-head CNN, SGD, MGDA-LN | 0.843 [0.827, 0.860] |
| six-head CNN, SGD, MGDA-LGN | 0.879 [0.866, 0.892] |
| six-head CNN, SGD, SVD-PGA | 0.868 [0.852, 0.884] |
| six-head CNN, SGD, OSNMF-PGA | 0.890 [0.876, 0.903] |
| six-head CNN, SGD, UPGrad | 0.896 [0.884, 0.909] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.911 | 0.900 |
| six-head CNN, SGD, LS | Cab Franc | 0.808 | 0.878 |
| six-head CNN, SGD, LS | Chardonnay | 0.952 | 0.967 |
| six-head CNN, SGD, LS | Vidal | 0.784 | 0.723 |
| six-head CNN, SGD, MGDA | Baco | 0.988 | 0.972 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.824 | 0.777 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.956 | 0.972 |
| six-head CNN, SGD, MGDA | Vidal | 0.744 | 0.791 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.992 | 0.980 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.796 | 0.822 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.968 | 0.927 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.796 | 0.816 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.911 | 0.919 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.740 | 0.822 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.988 | 0.895 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.732 | 0.729 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.996 | 0.972 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.816 | 0.797 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.960 | 0.934 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.744 | 0.805 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.992 | 1.000 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.812 | 0.746 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.932 | 0.979 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.736 | 0.760 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.984 | 0.972 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.808 | 0.824 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.968 | 0.984 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.800 | 0.781 |
| six-head CNN, SGD, UPGrad | Baco | 0.935 | 0.885 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.864 | 0.911 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.988 | 0.965 |
| six-head CNN, SGD, UPGrad | Vidal | 0.796 | 0.819 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 226 | 0 | 4 | 18 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 202 | 2 | 46 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 238 | 11 |
| six-head CNN, SGD, LS | Vidal | 25 | 27 | 2 | 196 |
| six-head CNN, SGD, MGDA | Baco | 245 | 0 | 3 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 206 | 2 | 42 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 3 | 239 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 56 | 2 | 186 |
| six-head CNN, SGD, MGDA-GN | Baco | 246 | 0 | 0 | 2 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 199 | 16 | 35 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA-GN | Vidal | 5 | 43 | 3 | 199 |
| six-head CNN, SGD, MGDA-LN | Baco | 226 | 0 | 4 | 18 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 2 | 185 | 15 | 48 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 1 | 0 | 247 | 2 |
| six-head CNN, SGD, MGDA-LN | Vidal | 17 | 40 | 10 | 183 |
| six-head CNN, SGD, MGDA-LGN | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 204 | 10 | 36 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 1 | 240 | 9 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 7 | 51 | 6 | 186 |
| six-head CNN, SGD, SVD-PGA | Baco | 246 | 0 | 0 | 2 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 203 | 4 | 43 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 4 | 233 | 13 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0 | 65 | 1 | 184 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 244 | 0 | 0 | 4 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 202 | 4 | 44 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 7 | 43 | 0 | 200 |
| six-head CNN, SGD, UPGrad | Baco | 232 | 0 | 1 | 15 |
| six-head CNN, SGD, UPGrad | Cab Franc | 5 | 216 | 2 | 27 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 1 | 247 | 2 |
| six-head CNN, SGD, UPGrad | Vidal | 25 | 20 | 6 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.576 [0.563, 0.588] | 0.741 [0.718, 0.765] | 0.491 [0.475, 0.507] | 0.430 [0.418, 0.440] | 0.544 [0.529, 0.557] |
| six-head CNN, SGD, MGDA | 0.618 [0.604, 0.630] | 0.678 [0.655, 0.702] | 0.586 [0.570, 0.602] | 0.459 [0.446, 0.471] | 0.547 [0.532, 0.562] |
| six-head CNN, SGD, MGDA-GN | 0.543 [0.521, 0.563] | 0.745 [0.710, 0.780] | 0.438 [0.414, 0.462] | 0.407 [0.390, 0.422] | 0.526 [0.505, 0.547] |
| six-head CNN, SGD, MGDA-LN | 0.639 [0.627, 0.651] | 0.663 [0.639, 0.686] | 0.627 [0.613, 0.641] | 0.479 [0.466, 0.491] | 0.556 [0.540, 0.571] |
| six-head CNN, SGD, MGDA-LGN | 0.627 [0.611, 0.643] | 0.757 [0.722, 0.788] | 0.560 [0.544, 0.576] | 0.471 [0.456, 0.485] | 0.580 [0.560, 0.599] |
| six-head CNN, SGD, SVD-PGA | 0.567 [0.551, 0.583] | 0.647 [0.616, 0.675] | 0.525 [0.505, 0.544] | 0.414 [0.399, 0.428] | 0.505 [0.485, 0.522] |
| six-head CNN, SGD, OSNMF-PGA | 0.600 [0.587, 0.614] | 0.710 [0.682, 0.741] | 0.544 [0.531, 0.558] | 0.446 [0.434, 0.459] | 0.548 [0.531, 0.565] |
| six-head CNN, SGD, UPGrad | 0.591 [0.578, 0.606] | 0.729 [0.710, 0.749] | 0.519 [0.501, 0.538] | 0.440 [0.428, 0.452] | 0.549 [0.536, 0.561] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 189 | 66 | 251 | 242 |
| six-head CNN, SGD, MGDA | 173 | 82 | 204 | 289 |
| six-head CNN, SGD, MGDA-GN | 190 | 65 | 277 | 216 |
| six-head CNN, SGD, MGDA-LN | 169 | 86 | 184 | 309 |
| six-head CNN, SGD, MGDA-LGN | 193 | 62 | 217 | 276 |
| six-head CNN, SGD, SVD-PGA | 165 | 90 | 234 | 259 |
| six-head CNN, SGD, OSNMF-PGA | 181 | 74 | 225 | 268 |
| six-head CNN, SGD, UPGrad | 186 | 69 | 237 | 256 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.646 [0.634, 0.658] | 0.738 [0.715, 0.762] | 0.615 [0.600, 0.631] | 0.398 [0.386, 0.410] | 0.517 [0.503, 0.531] |
| six-head CNN, SGD, MGDA | 0.709 [0.698, 0.719] | 0.676 [0.652, 0.699] | 0.721 [0.709, 0.732] | 0.455 [0.442, 0.468] | 0.544 [0.528, 0.559] |
| six-head CNN, SGD, MGDA-GN | 0.634 [0.616, 0.651] | 0.742 [0.707, 0.777] | 0.597 [0.578, 0.616] | 0.389 [0.372, 0.405] | 0.510 [0.488, 0.531] |
| six-head CNN, SGD, MGDA-LN | 0.725 [0.715, 0.735] | 0.660 [0.637, 0.684] | 0.748 [0.739, 0.759] | 0.475 [0.461, 0.489] | 0.552 [0.535, 0.569] |
| six-head CNN, SGD, MGDA-LGN | 0.706 [0.692, 0.720] | 0.754 [0.719, 0.785] | 0.690 [0.675, 0.705] | 0.456 [0.440, 0.473] | 0.568 [0.548, 0.588] |
| six-head CNN, SGD, SVD-PGA | 0.657 [0.643, 0.671] | 0.645 [0.613, 0.672] | 0.662 [0.646, 0.678] | 0.397 [0.381, 0.412] | 0.491 [0.472, 0.510] |
| six-head CNN, SGD, OSNMF-PGA | 0.693 [0.682, 0.704] | 0.707 [0.676, 0.734] | 0.689 [0.678, 0.699] | 0.439 [0.426, 0.453] | 0.542 [0.524, 0.560] |
| six-head CNN, SGD, UPGrad | 0.685 [0.673, 0.696] | 0.727 [0.707, 0.746] | 0.671 [0.656, 0.685] | 0.433 [0.420, 0.445] | 0.542 [0.528, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 189 | 67 | 286 | 456 |
| six-head CNN, SGD, MGDA | 173 | 83 | 207 | 535 |
| six-head CNN, SGD, MGDA-GN | 190 | 66 | 299 | 443 |
| six-head CNN, SGD, MGDA-LN | 169 | 87 | 187 | 555 |
| six-head CNN, SGD, MGDA-LGN | 193 | 63 | 230 | 512 |
| six-head CNN, SGD, SVD-PGA | 165 | 91 | 251 | 491 |
| six-head CNN, SGD, OSNMF-PGA | 181 | 75 | 231 | 511 |
| six-head CNN, SGD, UPGrad | 186 | 70 | 244 | 498 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.664 [0.651, 0.677] | 0.612 [0.595, 0.628] | 0.756 [0.740, 0.776] | 0.816 [0.804, 0.829] | 0.700 [0.686, 0.713] |
| six-head CNN, SGD, MGDA | 0.679 [0.664, 0.694] | 0.655 [0.636, 0.672] | 0.723 [0.695, 0.748] | 0.807 [0.791, 0.822] | 0.723 [0.708, 0.737] |
| six-head CNN, SGD, MGDA-GN | 0.674 [0.662, 0.686] | 0.617 [0.601, 0.631] | 0.776 [0.756, 0.795] | 0.829 [0.817, 0.842] | 0.707 [0.695, 0.720] |
| six-head CNN, SGD, MGDA-LN | 0.669 [0.656, 0.682] | 0.703 [0.688, 0.719] | 0.609 [0.587, 0.632] | 0.761 [0.750, 0.772] | 0.731 [0.719, 0.742] |
| six-head CNN, SGD, MGDA-LGN | 0.691 [0.679, 0.704] | 0.677 [0.661, 0.691] | 0.717 [0.695, 0.740] | 0.809 [0.796, 0.821] | 0.737 [0.725, 0.749] |
| six-head CNN, SGD, SVD-PGA | 0.685 [0.673, 0.697] | 0.644 [0.628, 0.658] | 0.759 [0.740, 0.778] | 0.825 [0.812, 0.838] | 0.723 [0.711, 0.735] |
| six-head CNN, SGD, OSNMF-PGA | 0.660 [0.647, 0.672] | 0.587 [0.571, 0.603] | 0.789 [0.767, 0.809] | 0.831 [0.816, 0.845] | 0.688 [0.675, 0.701] |
| six-head CNN, SGD, UPGrad | 0.662 [0.649, 0.675] | 0.603 [0.586, 0.619] | 0.767 [0.745, 0.789] | 0.821 [0.806, 0.835] | 0.695 [0.681, 0.708] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 390 | 247 | 88 | 273 |
| six-head CNN, SGD, MGDA | 417 | 220 | 100 | 261 |
| six-head CNN, SGD, MGDA-GN | 393 | 244 | 81 | 280 |
| six-head CNN, SGD, MGDA-LN | 448 | 189 | 141 | 220 |
| six-head CNN, SGD, MGDA-LGN | 431 | 206 | 102 | 259 |
| six-head CNN, SGD, SVD-PGA | 410 | 227 | 87 | 274 |
| six-head CNN, SGD, OSNMF-PGA | 374 | 263 | 76 | 285 |
| six-head CNN, SGD, UPGrad | 384 | 253 | 84 | 277 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.571 [0.556, 0.586] | 0.391 [0.369, 0.414] | 0.773 [0.753, 0.793] | 0.660 [0.637, 0.682] | 0.491 [0.468, 0.513] |
| six-head CNN, SGD, MGDA | 0.591 [0.571, 0.610] | 0.460 [0.432, 0.487] | 0.739 [0.710, 0.764] | 0.664 [0.637, 0.691] | 0.543 [0.517, 0.568] |
| six-head CNN, SGD, MGDA-GN | 0.587 [0.572, 0.602] | 0.404 [0.384, 0.424] | 0.793 [0.773, 0.812] | 0.687 [0.662, 0.710] | 0.509 [0.488, 0.529] |
| six-head CNN, SGD, MGDA-LN | 0.574 [0.556, 0.590] | 0.528 [0.503, 0.553] | 0.625 [0.602, 0.648] | 0.613 [0.594, 0.631] | 0.567 [0.547, 0.586] |
| six-head CNN, SGD, MGDA-LGN | 0.612 [0.598, 0.627] | 0.505 [0.485, 0.525] | 0.733 [0.710, 0.756] | 0.680 [0.660, 0.701] | 0.580 [0.562, 0.597] |
| six-head CNN, SGD, SVD-PGA | 0.596 [0.582, 0.612] | 0.437 [0.414, 0.460] | 0.776 [0.753, 0.798] | 0.687 [0.664, 0.711] | 0.534 [0.513, 0.555] |
| six-head CNN, SGD, OSNMF-PGA | 0.561 [0.545, 0.578] | 0.343 [0.321, 0.366] | 0.807 [0.784, 0.827] | 0.667 [0.638, 0.694] | 0.453 [0.429, 0.478] |
| six-head CNN, SGD, UPGrad | 0.563 [0.545, 0.580] | 0.364 [0.338, 0.389] | 0.787 [0.764, 0.810] | 0.658 [0.628, 0.687] | 0.468 [0.442, 0.493] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 155 | 241 | 80 | 272 |
| six-head CNN, SGD, MGDA | 182 | 214 | 92 | 260 |
| six-head CNN, SGD, MGDA-GN | 160 | 236 | 73 | 279 |
| six-head CNN, SGD, MGDA-LN | 209 | 187 | 132 | 220 |
| six-head CNN, SGD, MGDA-LGN | 200 | 196 | 94 | 258 |
| six-head CNN, SGD, SVD-PGA | 173 | 223 | 79 | 273 |
| six-head CNN, SGD, OSNMF-PGA | 136 | 260 | 68 | 284 |
| six-head CNN, SGD, UPGrad | 144 | 252 | 75 | 277 |
