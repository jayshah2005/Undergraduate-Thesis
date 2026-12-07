# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.910 [0.899, 0.921] |
| six-head CNN, SGD, MGDA | 0.853 [0.838, 0.869] |
| six-head CNN, SGD, MGDA-GN | 0.873 [0.858, 0.887] |
| six-head CNN, SGD, MGDA-LN | 0.861 [0.845, 0.877] |
| six-head CNN, SGD, MGDA-LGN | 0.876 [0.862, 0.889] |
| six-head CNN, SGD, SVD-PGA | 0.866 [0.851, 0.882] |
| six-head CNN, SGD, OSNMF-PGA | 0.864 [0.849, 0.878] |
| six-head CNN, SGD, UPGrad | 0.907 [0.895, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.956 | 0.956 |
| six-head CNN, SGD, LS | Cab Franc | 0.888 | 0.851 |
| six-head CNN, SGD, LS | Chardonnay | 0.988 | 0.972 |
| six-head CNN, SGD, LS | Vidal | 0.808 | 0.860 |
| six-head CNN, SGD, MGDA | Baco | 0.895 | 0.974 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.776 | 0.795 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.927 |
| six-head CNN, SGD, MGDA | Vidal | 0.768 | 0.727 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.988 | 0.972 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.748 | 0.810 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.964 | 0.920 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.792 | 0.783 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.984 | 0.942 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.772 | 0.798 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.944 | 0.967 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.744 | 0.735 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.996 | 0.976 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.700 | 0.829 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.980 | 0.872 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.828 | 0.818 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.952 | 0.983 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.756 | 0.794 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.968 | 0.910 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.788 | 0.776 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.988 | 0.992 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.752 | 0.764 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.972 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.760 | 0.734 |
| six-head CNN, SGD, UPGrad | Baco | 0.919 | 0.970 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.940 | 0.833 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.984 | 0.943 |
| six-head CNN, SGD, UPGrad | Vidal | 0.784 | 0.891 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237 | 0 | 5 | 6 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 222 | 2 | 26 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 2 | 247 | 1 |
| six-head CNN, SGD, LS | Vidal | 11 | 37 | 0 | 202 |
| six-head CNN, SGD, MGDA | Baco | 222 | 0 | 10 | 16 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 194 | 7 | 49 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 50 | 2 | 192 |
| six-head CNN, SGD, MGDA-GN | Baco | 245 | 0 | 3 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 187 | 17 | 46 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, MGDA-GN | Vidal | 7 | 44 | 1 | 198 |
| six-head CNN, SGD, MGDA-LN | Baco | 244 | 0 | 1 | 3 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 2 | 193 | 4 | 51 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 1 | 236 | 13 |
| six-head CNN, SGD, MGDA-LN | Vidal | 13 | 48 | 3 | 186 |
| six-head CNN, SGD, MGDA-LGN | Baco | 247 | 0 | 0 | 1 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 175 | 35 | 40 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 6 | 36 | 1 | 207 |
| six-head CNN, SGD, SVD-PGA | Baco | 236 | 0 | 9 | 3 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 189 | 14 | 47 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, SGD, SVD-PGA | Vidal | 4 | 48 | 1 | 197 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 245 | 0 | 2 | 1 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 188 | 4 | 58 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 239 | 10 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 2 | 57 | 1 | 190 |
| six-head CNN, SGD, UPGrad | Baco | 228 | 0 | 11 | 9 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 235 | 4 | 11 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, SGD, UPGrad | Vidal | 7 | 47 | 0 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.622 [0.608, 0.636] | 0.827 [0.800, 0.851] | 0.515 [0.499, 0.531] | 0.469 [0.458, 0.481] | 0.599 [0.583, 0.614] |
| six-head CNN, SGD, MGDA | 0.587 [0.571, 0.604] | 0.529 [0.494, 0.565] | 0.617 [0.600, 0.635] | 0.417 [0.398, 0.436] | 0.466 [0.442, 0.491] |
| six-head CNN, SGD, MGDA-GN | 0.600 [0.584, 0.616] | 0.855 [0.824, 0.882] | 0.469 [0.448, 0.489] | 0.454 [0.441, 0.467] | 0.593 [0.577, 0.608] |
| six-head CNN, SGD, MGDA-LN | 0.580 [0.567, 0.594] | 0.745 [0.722, 0.765] | 0.495 [0.477, 0.513] | 0.433 [0.422, 0.444] | 0.548 [0.534, 0.561] |
| six-head CNN, SGD, MGDA-LGN | 0.578 [0.556, 0.599] | 0.600 [0.561, 0.639] | 0.566 [0.540, 0.590] | 0.417 [0.396, 0.438] | 0.492 [0.465, 0.518] |
| six-head CNN, SGD, SVD-PGA | 0.591 [0.572, 0.610] | 0.773 [0.733, 0.812] | 0.497 [0.477, 0.519] | 0.443 [0.427, 0.458] | 0.563 [0.541, 0.583] |
| six-head CNN, SGD, OSNMF-PGA | 0.596 [0.578, 0.615] | 0.749 [0.714, 0.784] | 0.517 [0.495, 0.540] | 0.445 [0.429, 0.462] | 0.558 [0.537, 0.579] |
| six-head CNN, SGD, UPGrad | 0.588 [0.570, 0.607] | 0.788 [0.757, 0.820] | 0.485 [0.462, 0.509] | 0.442 [0.428, 0.457] | 0.566 [0.547, 0.585] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 211 | 44 | 239 | 254 |
| six-head CNN, SGD, MGDA | 135 | 120 | 189 | 304 |
| six-head CNN, SGD, MGDA-GN | 218 | 37 | 262 | 231 |
| six-head CNN, SGD, MGDA-LN | 190 | 65 | 249 | 244 |
| six-head CNN, SGD, MGDA-LGN | 153 | 102 | 214 | 279 |
| six-head CNN, SGD, SVD-PGA | 197 | 58 | 248 | 245 |
| six-head CNN, SGD, OSNMF-PGA | 191 | 64 | 238 | 255 |
| six-head CNN, SGD, UPGrad | 201 | 54 | 254 | 239 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.671 [0.657, 0.684] | 0.824 [0.797, 0.852] | 0.619 [0.602, 0.633] | 0.427 [0.414, 0.440] | 0.563 [0.547, 0.578] |
| six-head CNN, SGD, MGDA | 0.669 [0.654, 0.684] | 0.527 [0.492, 0.562] | 0.718 [0.702, 0.733] | 0.392 [0.372, 0.413] | 0.450 [0.425, 0.474] |
| six-head CNN, SGD, MGDA-GN | 0.692 [0.679, 0.705] | 0.852 [0.824, 0.879] | 0.637 [0.623, 0.652] | 0.448 [0.435, 0.461] | 0.587 [0.570, 0.604] |
| six-head CNN, SGD, MGDA-LN | 0.663 [0.650, 0.675] | 0.742 [0.719, 0.766] | 0.636 [0.620, 0.651] | 0.413 [0.400, 0.425] | 0.531 [0.516, 0.545] |
| six-head CNN, SGD, MGDA-LGN | 0.657 [0.639, 0.676] | 0.598 [0.559, 0.637] | 0.678 [0.658, 0.698] | 0.390 [0.369, 0.413] | 0.472 [0.445, 0.499] |
| six-head CNN, SGD, SVD-PGA | 0.685 [0.670, 0.700] | 0.770 [0.730, 0.809] | 0.656 [0.640, 0.671] | 0.436 [0.419, 0.452] | 0.556 [0.534, 0.579] |
| six-head CNN, SGD, OSNMF-PGA | 0.695 [0.681, 0.709] | 0.746 [0.711, 0.781] | 0.678 [0.664, 0.691] | 0.444 [0.428, 0.461] | 0.557 [0.536, 0.578] |
| six-head CNN, SGD, UPGrad | 0.622 [0.607, 0.638] | 0.785 [0.754, 0.816] | 0.566 [0.547, 0.585] | 0.384 [0.371, 0.398] | 0.516 [0.498, 0.534] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 211 | 45 | 283 | 459 |
| six-head CNN, SGD, MGDA | 135 | 121 | 209 | 533 |
| six-head CNN, SGD, MGDA-GN | 218 | 38 | 269 | 473 |
| six-head CNN, SGD, MGDA-LN | 190 | 66 | 270 | 472 |
| six-head CNN, SGD, MGDA-LGN | 153 | 103 | 239 | 503 |
| six-head CNN, SGD, SVD-PGA | 197 | 59 | 255 | 487 |
| six-head CNN, SGD, OSNMF-PGA | 191 | 65 | 239 | 503 |
| six-head CNN, SGD, UPGrad | 201 | 55 | 322 | 420 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.672 [0.658, 0.685] | 0.656 [0.639, 0.672] | 0.701 [0.679, 0.720] | 0.795 [0.782, 0.807] | 0.719 [0.705, 0.731] |
| six-head CNN, SGD, MGDA | 0.688 [0.676, 0.700] | 0.650 [0.634, 0.666] | 0.756 [0.740, 0.773] | 0.825 [0.814, 0.836] | 0.727 [0.715, 0.739] |
| six-head CNN, SGD, MGDA-GN | 0.673 [0.662, 0.683] | 0.617 [0.603, 0.631] | 0.773 [0.762, 0.784] | 0.827 [0.820, 0.835] | 0.707 [0.695, 0.717] |
| six-head CNN, SGD, MGDA-LN | 0.664 [0.650, 0.678] | 0.639 [0.620, 0.658] | 0.709 [0.687, 0.731] | 0.795 [0.783, 0.808] | 0.708 [0.694, 0.722] |
| six-head CNN, SGD, MGDA-LGN | 0.689 [0.678, 0.700] | 0.675 [0.661, 0.689] | 0.715 [0.695, 0.734] | 0.807 [0.796, 0.818] | 0.735 [0.725, 0.746] |
| six-head CNN, SGD, SVD-PGA | 0.679 [0.667, 0.690] | 0.637 [0.623, 0.651] | 0.753 [0.734, 0.773] | 0.820 [0.808, 0.832] | 0.717 [0.706, 0.728] |
| six-head CNN, SGD, OSNMF-PGA | 0.686 [0.674, 0.698] | 0.637 [0.622, 0.651] | 0.773 [0.753, 0.792] | 0.832 [0.820, 0.845] | 0.722 [0.709, 0.733] |
| six-head CNN, SGD, UPGrad | 0.653 [0.640, 0.666] | 0.595 [0.579, 0.611] | 0.756 [0.734, 0.778] | 0.812 [0.797, 0.827] | 0.687 [0.673, 0.700] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 418 | 219 | 108 | 253 |
| six-head CNN, SGD, MGDA | 414 | 223 | 88 | 273 |
| six-head CNN, SGD, MGDA-GN | 393 | 244 | 82 | 279 |
| six-head CNN, SGD, MGDA-LN | 407 | 230 | 105 | 256 |
| six-head CNN, SGD, MGDA-LGN | 430 | 207 | 103 | 258 |
| six-head CNN, SGD, SVD-PGA | 406 | 231 | 89 | 272 |
| six-head CNN, SGD, OSNMF-PGA | 406 | 231 | 82 | 279 |
| six-head CNN, SGD, UPGrad | 379 | 258 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.578 [0.561, 0.595] | 0.455 [0.429, 0.480] | 0.716 [0.696, 0.739] | 0.643 [0.622, 0.665] | 0.533 [0.510, 0.554] |
| six-head CNN, SGD, MGDA | 0.599 [0.584, 0.614] | 0.444 [0.422, 0.470] | 0.773 [0.756, 0.793] | 0.688 [0.668, 0.709] | 0.540 [0.519, 0.562] |
| six-head CNN, SGD, MGDA-GN | 0.584 [0.572, 0.596] | 0.402 [0.381, 0.422] | 0.790 [0.778, 0.801] | 0.682 [0.667, 0.699] | 0.506 [0.487, 0.524] |
| six-head CNN, SGD, MGDA-LN | 0.575 [0.557, 0.594] | 0.442 [0.414, 0.470] | 0.724 [0.702, 0.744] | 0.643 [0.620, 0.667] | 0.524 [0.498, 0.549] |
| six-head CNN, SGD, MGDA-LGN | 0.603 [0.590, 0.616] | 0.490 [0.470, 0.510] | 0.730 [0.710, 0.747] | 0.671 [0.654, 0.689] | 0.566 [0.549, 0.584] |
| six-head CNN, SGD, SVD-PGA | 0.591 [0.578, 0.606] | 0.429 [0.409, 0.449] | 0.773 [0.753, 0.793] | 0.680 [0.659, 0.702] | 0.526 [0.507, 0.545] |
| six-head CNN, SGD, OSNMF-PGA | 0.595 [0.579, 0.611] | 0.419 [0.394, 0.444] | 0.793 [0.773, 0.812] | 0.695 [0.671, 0.718] | 0.523 [0.500, 0.546] |
| six-head CNN, SGD, UPGrad | 0.553 [0.536, 0.570] | 0.356 [0.333, 0.379] | 0.776 [0.750, 0.798] | 0.641 [0.611, 0.670] | 0.458 [0.433, 0.482] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 180 | 216 | 100 | 252 |
| six-head CNN, SGD, MGDA | 176 | 220 | 80 | 272 |
| six-head CNN, SGD, MGDA-GN | 159 | 237 | 74 | 278 |
| six-head CNN, SGD, MGDA-LN | 175 | 221 | 97 | 255 |
| six-head CNN, SGD, MGDA-LGN | 194 | 202 | 95 | 257 |
| six-head CNN, SGD, SVD-PGA | 170 | 226 | 80 | 272 |
| six-head CNN, SGD, OSNMF-PGA | 166 | 230 | 73 | 279 |
| six-head CNN, SGD, UPGrad | 141 | 255 | 79 | 273 |
