# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.910 [0.899, 0.921] |
| six-head CNN, AdamW, MGDA | 0.877 [0.859, 0.894] |
| six-head CNN, AdamW, MGDA-GN | 0.763 [0.746, 0.779] |
| six-head CNN, AdamW, MGDA-LN | 0.804 [0.788, 0.820] |
| six-head CNN, AdamW, MGDA-LGN | 0.802 [0.784, 0.820] |
| six-head CNN, AdamW, SVD-PGA | 0.800 [0.788, 0.811] |
| six-head CNN, AdamW, OSNMF-PGA | 0.785 [0.770, 0.800] |
| six-head CNN, AdamW, UPGrad | 0.867 [0.854, 0.881] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.960 | 0.979 |
| six-head CNN, AdamW, LS | Cab Franc | 0.940 | 0.805 |
| six-head CNN, AdamW, LS | Chardonnay | 0.992 | 0.939 |
| six-head CNN, AdamW, LS | Vidal | 0.748 | 0.940 |
| six-head CNN, AdamW, MGDA | Baco | 0.895 | 1.000 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.832 | 0.803 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.976 | 0.961 |
| six-head CNN, AdamW, MGDA | Vidal | 0.804 | 0.764 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.746 | 0.804 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.844 | 0.796 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.792 | 0.789 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.668 | 0.663 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.956 | 0.809 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.684 | 0.822 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.988 | 0.755 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.588 | 0.865 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.806 | 0.905 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.712 | 0.881 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.940 | 0.664 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.748 | 0.846 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.798 | 0.725 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.852 | 0.859 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.980 | 0.752 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.568 | 0.940 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.871 | 0.885 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.912 | 0.695 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.788 | 0.749 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.568 | 0.871 |
| six-head CNN, AdamW, UPGrad | Baco | 0.871 | 0.896 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.868 | 0.816 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.988 | 0.950 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.740 | 0.801 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 238 | 0 | 5 | 5 |
| six-head CNN, AdamW, LS | Cab Franc | 2 | 235 | 6 | 7 |
| six-head CNN, AdamW, LS | Chardonnay | 1 | 1 | 248 | 0 |
| six-head CNN, AdamW, LS | Vidal | 2 | 56 | 5 | 187 |
| six-head CNN, AdamW, MGDA | Baco | 222 | 1 | 8 | 17 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0 | 208 | 1 | 41 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 2 | 244 | 4 |
| six-head CNN, AdamW, MGDA | Vidal | 0 | 48 | 1 | 201 |
| six-head CNN, AdamW, MGDA-GN | Baco | 185 | 0 | 42 | 21 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 4 | 211 | 3 | 32 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 19 | 1 | 198 | 32 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 22 | 53 | 8 | 167 |
| six-head CNN, AdamW, MGDA-LN | Baco | 237 | 6 | 5 | 0 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 21 | 171 | 38 | 20 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 35 | 31 | 37 | 147 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 200 | 0 | 34 | 14 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 5 | 178 | 51 | 16 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 11 | 235 | 4 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 16 | 13 | 34 | 187 |
| six-head CNN, AdamW, SVD-PGA | Baco | 198 | 0 | 46 | 4 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 27 | 213 | 5 | 5 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 1 | 4 | 245 | 0 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 47 | 31 | 30 | 142 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 216 | 3 | 18 | 11 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 8 | 228 | 6 | 8 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 51 | 197 | 2 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 20 | 46 | 42 | 142 |
| six-head CNN, AdamW, UPGrad | Baco | 216 | 0 | 10 | 22 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 8 | 217 | 1 | 24 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 3 | 0 | 247 | 0 |
| six-head CNN, AdamW, UPGrad | Vidal | 14 | 49 | 2 | 185 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.616 [0.600, 0.634] | 0.800 [0.776, 0.824] | 0.521 [0.501, 0.542] | 0.464 [0.451, 0.478] | 0.587 [0.572, 0.602] |
| six-head CNN, AdamW, MGDA | 0.579 [0.563, 0.595] | 0.620 [0.588, 0.647] | 0.558 [0.540, 0.574] | 0.420 [0.404, 0.436] | 0.501 [0.481, 0.520] |
| six-head CNN, AdamW, MGDA-GN | 0.594 [0.576, 0.612] | 0.824 [0.792, 0.855] | 0.475 [0.452, 0.497] | 0.448 [0.434, 0.462] | 0.580 [0.562, 0.598] |
| six-head CNN, AdamW, MGDA-LN | 0.627 [0.611, 0.642] | 0.627 [0.600, 0.655] | 0.627 [0.606, 0.647] | 0.465 [0.448, 0.481] | 0.534 [0.515, 0.552] |
| six-head CNN, AdamW, MGDA-LGN | 0.571 [0.551, 0.591] | 0.741 [0.706, 0.776] | 0.483 [0.460, 0.507] | 0.426 [0.409, 0.442] | 0.541 [0.519, 0.562] |
| six-head CNN, AdamW, SVD-PGA | 0.571 [0.555, 0.587] | 0.714 [0.682, 0.741] | 0.497 [0.479, 0.517] | 0.423 [0.410, 0.437] | 0.531 [0.513, 0.548] |
| six-head CNN, AdamW, OSNMF-PGA | 0.639 [0.618, 0.660] | 0.722 [0.682, 0.757] | 0.596 [0.572, 0.621] | 0.480 [0.460, 0.501] | 0.577 [0.553, 0.602] |
| six-head CNN, AdamW, UPGrad | 0.600 [0.584, 0.616] | 0.667 [0.643, 0.694] | 0.566 [0.546, 0.586] | 0.443 [0.428, 0.458] | 0.532 [0.516, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 204 | 51 | 236 | 257 |
| six-head CNN, AdamW, MGDA | 158 | 97 | 218 | 275 |
| six-head CNN, AdamW, MGDA-GN | 210 | 45 | 259 | 234 |
| six-head CNN, AdamW, MGDA-LN | 160 | 95 | 184 | 309 |
| six-head CNN, AdamW, MGDA-LGN | 189 | 66 | 255 | 238 |
| six-head CNN, AdamW, SVD-PGA | 182 | 73 | 248 | 245 |
| six-head CNN, AdamW, OSNMF-PGA | 184 | 71 | 199 | 294 |
| six-head CNN, AdamW, UPGrad | 170 | 85 | 214 | 279 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.705 [0.692, 0.718] | 0.797 [0.773, 0.820] | 0.674 [0.658, 0.690] | 0.457 [0.444, 0.471] | 0.581 [0.566, 0.597] |
| six-head CNN, AdamW, MGDA | 0.678 [0.665, 0.690] | 0.617 [0.586, 0.648] | 0.699 [0.686, 0.712] | 0.415 [0.399, 0.431] | 0.496 [0.477, 0.516] |
| six-head CNN, AdamW, MGDA-GN | 0.684 [0.670, 0.699] | 0.820 [0.789, 0.852] | 0.637 [0.621, 0.655] | 0.438 [0.424, 0.453] | 0.571 [0.553, 0.590] |
| six-head CNN, AdamW, MGDA-LN | 0.709 [0.695, 0.722] | 0.625 [0.598, 0.652] | 0.739 [0.722, 0.753] | 0.452 [0.434, 0.470] | 0.525 [0.504, 0.543] |
| six-head CNN, AdamW, MGDA-LGN | 0.622 [0.606, 0.637] | 0.738 [0.703, 0.777] | 0.582 [0.566, 0.600] | 0.379 [0.363, 0.393] | 0.501 [0.480, 0.521] |
| six-head CNN, AdamW, SVD-PGA | 0.660 [0.646, 0.674] | 0.711 [0.680, 0.738] | 0.643 [0.628, 0.659] | 0.407 [0.392, 0.422] | 0.518 [0.499, 0.535] |
| six-head CNN, AdamW, OSNMF-PGA | 0.717 [0.700, 0.734] | 0.719 [0.684, 0.758] | 0.717 [0.698, 0.736] | 0.467 [0.446, 0.488] | 0.566 [0.542, 0.591] |
| six-head CNN, AdamW, UPGrad | 0.697 [0.685, 0.709] | 0.664 [0.641, 0.688] | 0.709 [0.694, 0.722] | 0.440 [0.425, 0.455] | 0.530 [0.512, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 204 | 52 | 242 | 500 |
| six-head CNN, AdamW, MGDA | 158 | 98 | 223 | 519 |
| six-head CNN, AdamW, MGDA-GN | 210 | 46 | 269 | 473 |
| six-head CNN, AdamW, MGDA-LN | 160 | 96 | 194 | 548 |
| six-head CNN, AdamW, MGDA-LGN | 189 | 67 | 310 | 432 |
| six-head CNN, AdamW, SVD-PGA | 182 | 74 | 265 | 477 |
| six-head CNN, AdamW, OSNMF-PGA | 184 | 72 | 210 | 532 |
| six-head CNN, AdamW, UPGrad | 170 | 86 | 216 | 526 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.673 [0.663, 0.683] | 0.664 [0.651, 0.677] | 0.690 [0.670, 0.709] | 0.791 [0.780, 0.801] | 0.722 [0.712, 0.731] |
| six-head CNN, AdamW, MGDA | 0.646 [0.633, 0.660] | 0.571 [0.554, 0.589] | 0.778 [0.756, 0.801] | 0.820 [0.805, 0.835] | 0.673 [0.659, 0.688] |
| six-head CNN, AdamW, MGDA-GN | 0.688 [0.674, 0.702] | 0.722 [0.708, 0.738] | 0.629 [0.601, 0.659] | 0.774 [0.760, 0.789] | 0.747 [0.735, 0.759] |
| six-head CNN, AdamW, MGDA-LN | 0.676 [0.661, 0.692] | 0.669 [0.650, 0.688] | 0.690 [0.662, 0.715] | 0.792 [0.777, 0.806] | 0.725 [0.711, 0.739] |
| six-head CNN, AdamW, MGDA-LGN | 0.642 [0.626, 0.657] | 0.568 [0.549, 0.587] | 0.773 [0.751, 0.795] | 0.815 [0.799, 0.830] | 0.670 [0.654, 0.685] |
| six-head CNN, AdamW, SVD-PGA | 0.700 [0.686, 0.713] | 0.686 [0.673, 0.700] | 0.726 [0.698, 0.751] | 0.815 [0.800, 0.830] | 0.745 [0.733, 0.757] |
| six-head CNN, AdamW, OSNMF-PGA | 0.672 [0.658, 0.685] | 0.633 [0.614, 0.651] | 0.742 [0.723, 0.762] | 0.812 [0.800, 0.825] | 0.711 [0.698, 0.725] |
| six-head CNN, AdamW, UPGrad | 0.686 [0.672, 0.700] | 0.678 [0.662, 0.694] | 0.701 [0.676, 0.726] | 0.800 [0.787, 0.815] | 0.734 [0.722, 0.746] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 423 | 214 | 112 | 249 |
| six-head CNN, AdamW, MGDA | 364 | 273 | 80 | 281 |
| six-head CNN, AdamW, MGDA-GN | 460 | 177 | 134 | 227 |
| six-head CNN, AdamW, MGDA-LN | 426 | 211 | 112 | 249 |
| six-head CNN, AdamW, MGDA-LGN | 362 | 275 | 82 | 279 |
| six-head CNN, AdamW, SVD-PGA | 437 | 200 | 99 | 262 |
| six-head CNN, AdamW, OSNMF-PGA | 403 | 234 | 93 | 268 |
| six-head CNN, AdamW, UPGrad | 432 | 205 | 108 | 253 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.579 [0.566, 0.592] | 0.467 [0.449, 0.485] | 0.705 [0.685, 0.724] | 0.640 [0.623, 0.658] | 0.540 [0.524, 0.556] |
| six-head CNN, AdamW, MGDA | 0.544 [0.527, 0.561] | 0.318 [0.293, 0.343] | 0.798 [0.778, 0.818] | 0.640 [0.608, 0.670] | 0.425 [0.397, 0.452] |
| six-head CNN, AdamW, MGDA-GN | 0.596 [0.579, 0.615] | 0.553 [0.530, 0.578] | 0.645 [0.616, 0.673] | 0.637 [0.617, 0.659] | 0.592 [0.573, 0.612] |
| six-head CNN, AdamW, MGDA-LN | 0.592 [0.574, 0.611] | 0.492 [0.465, 0.518] | 0.705 [0.679, 0.733] | 0.652 [0.629, 0.677] | 0.561 [0.537, 0.584] |
| six-head CNN, AdamW, MGDA-LGN | 0.548 [0.529, 0.567] | 0.333 [0.306, 0.361] | 0.790 [0.767, 0.812] | 0.641 [0.608, 0.672] | 0.439 [0.409, 0.468] |
| six-head CNN, AdamW, SVD-PGA | 0.614 [0.596, 0.631] | 0.500 [0.477, 0.523] | 0.741 [0.713, 0.770] | 0.685 [0.660, 0.710] | 0.578 [0.558, 0.598] |
| six-head CNN, AdamW, OSNMF-PGA | 0.591 [0.575, 0.607] | 0.442 [0.417, 0.467] | 0.759 [0.739, 0.778] | 0.673 [0.652, 0.697] | 0.534 [0.511, 0.556] |
| six-head CNN, AdamW, UPGrad | 0.594 [0.576, 0.611] | 0.485 [0.460, 0.508] | 0.716 [0.693, 0.741] | 0.658 [0.635, 0.682] | 0.558 [0.535, 0.578] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 185 | 211 | 104 | 248 |
| six-head CNN, AdamW, MGDA | 126 | 270 | 71 | 281 |
| six-head CNN, AdamW, MGDA-GN | 219 | 177 | 125 | 227 |
| six-head CNN, AdamW, MGDA-LN | 195 | 201 | 104 | 248 |
| six-head CNN, AdamW, MGDA-LGN | 132 | 264 | 74 | 278 |
| six-head CNN, AdamW, SVD-PGA | 198 | 198 | 91 | 261 |
| six-head CNN, AdamW, OSNMF-PGA | 175 | 221 | 85 | 267 |
| six-head CNN, AdamW, UPGrad | 192 | 204 | 100 | 252 |
