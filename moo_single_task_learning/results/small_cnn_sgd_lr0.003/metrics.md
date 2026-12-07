# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.884 [0.869, 0.898] |
| six-head CNN, SGD, MGDA | 0.887 [0.873, 0.901] |
| six-head CNN, SGD, MGDA-GN | 0.885 [0.869, 0.900] |
| six-head CNN, SGD, MGDA-LN | 0.845 [0.830, 0.860] |
| six-head CNN, SGD, MGDA-LGN | 0.900 [0.887, 0.913] |
| six-head CNN, SGD, SVD-PGA | 0.891 [0.878, 0.904] |
| six-head CNN, SGD, OSNMF-PGA | 0.887 [0.873, 0.901] |
| six-head CNN, SGD, UPGrad | 0.909 [0.897, 0.920] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.935 | 0.979 |
| six-head CNN, SGD, LS | Cab Franc | 0.828 | 0.818 |
| six-head CNN, SGD, LS | Chardonnay | 0.976 | 0.968 |
| six-head CNN, SGD, LS | Vidal | 0.796 | 0.777 |
| six-head CNN, SGD, MGDA | Baco | 0.976 | 0.996 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.872 | 0.765 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.912 | 0.974 |
| six-head CNN, SGD, MGDA | Vidal | 0.788 | 0.835 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.960 | 0.992 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.828 | 0.821 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.940 | 0.955 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.812 | 0.781 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.895 | 0.969 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.812 | 0.812 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.904 | 0.915 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.768 | 0.706 |
| six-head CNN, SGD, MGDA-LGN | Baco | 1.000 | 0.958 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.836 | 0.829 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.980 | 0.976 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.784 | 0.831 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.988 | 0.984 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.816 | 0.813 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.968 | 0.953 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.792 | 0.811 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.996 | 0.996 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.776 | 0.815 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.984 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.820 | 0.762 |
| six-head CNN, SGD, UPGrad | Baco | 0.964 | 0.972 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.896 | 0.830 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.988 | 0.969 |
| six-head CNN, SGD, UPGrad | Vidal | 0.788 | 0.868 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 232 | 0 | 4 | 12 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 207 | 4 | 39 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, LS | Vidal | 5 | 46 | 0 | 199 |
| six-head CNN, SGD, MGDA | Baco | 242 | 0 | 6 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 218 | 0 | 32 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 15 | 228 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 52 | 0 | 197 |
| six-head CNN, SGD, MGDA-GN | Baco | 238 | 0 | 10 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 207 | 1 | 42 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 235 | 15 |
| six-head CNN, SGD, MGDA-GN | Vidal | 2 | 45 | 0 | 203 |
| six-head CNN, SGD, MGDA-LN | Baco | 222 | 0 | 12 | 14 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 203 | 5 | 42 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 0 | 226 | 24 |
| six-head CNN, SGD, MGDA-LN | Vidal | 7 | 47 | 4 | 192 |
| six-head CNN, SGD, MGDA-LGN | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 209 | 6 | 35 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 11 | 43 | 0 | 196 |
| six-head CNN, SGD, SVD-PGA | Baco | 245 | 0 | 3 | 0 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 204 | 8 | 38 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, SVD-PGA | Vidal | 4 | 47 | 1 | 198 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 194 | 3 | 53 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 1 | 44 | 0 | 205 |
| six-head CNN, SGD, UPGrad | Baco | 239 | 0 | 7 | 2 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 224 | 1 | 25 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, SGD, UPGrad | Vidal | 7 | 46 | 0 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.588 [0.575, 0.600] | 0.725 [0.706, 0.745] | 0.517 [0.501, 0.533] | 0.437 [0.426, 0.448] | 0.546 [0.532, 0.558] |
| six-head CNN, SGD, MGDA | 0.557 [0.540, 0.576] | 0.639 [0.604, 0.675] | 0.515 [0.493, 0.538] | 0.405 [0.388, 0.423] | 0.496 [0.474, 0.518] |
| six-head CNN, SGD, MGDA-GN | 0.568 [0.552, 0.584] | 0.780 [0.753, 0.808] | 0.458 [0.438, 0.481] | 0.427 [0.415, 0.439] | 0.552 [0.537, 0.567] |
| six-head CNN, SGD, MGDA-LN | 0.616 [0.602, 0.631] | 0.651 [0.624, 0.678] | 0.598 [0.582, 0.615] | 0.456 [0.441, 0.471] | 0.536 [0.517, 0.555] |
| six-head CNN, SGD, MGDA-LGN | 0.578 [0.557, 0.598] | 0.702 [0.671, 0.733] | 0.513 [0.487, 0.538] | 0.427 [0.411, 0.444] | 0.531 [0.512, 0.551] |
| six-head CNN, SGD, SVD-PGA | 0.561 [0.547, 0.576] | 0.855 [0.824, 0.882] | 0.410 [0.394, 0.426] | 0.428 [0.417, 0.439] | 0.571 [0.555, 0.585] |
| six-head CNN, SGD, OSNMF-PGA | 0.598 [0.580, 0.615] | 0.820 [0.788, 0.851] | 0.483 [0.460, 0.505] | 0.450 [0.437, 0.465] | 0.581 [0.563, 0.599] |
| six-head CNN, SGD, UPGrad | 0.634 [0.622, 0.644] | 0.769 [0.745, 0.788] | 0.564 [0.550, 0.578] | 0.477 [0.466, 0.487] | 0.589 [0.574, 0.602] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 70 | 238 | 255 |
| six-head CNN, SGD, MGDA | 163 | 92 | 239 | 254 |
| six-head CNN, SGD, MGDA-GN | 199 | 56 | 267 | 226 |
| six-head CNN, SGD, MGDA-LN | 166 | 89 | 198 | 295 |
| six-head CNN, SGD, MGDA-LGN | 179 | 76 | 240 | 253 |
| six-head CNN, SGD, SVD-PGA | 218 | 37 | 291 | 202 |
| six-head CNN, SGD, OSNMF-PGA | 209 | 46 | 255 | 238 |
| six-head CNN, SGD, UPGrad | 196 | 59 | 215 | 278 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.675 [0.662, 0.687] | 0.723 [0.703, 0.742] | 0.659 [0.644, 0.674] | 0.422 [0.410, 0.435] | 0.533 [0.519, 0.547] |
| six-head CNN, SGD, MGDA | 0.634 [0.618, 0.648] | 0.637 [0.598, 0.672] | 0.633 [0.617, 0.650] | 0.375 [0.357, 0.391] | 0.472 [0.449, 0.494] |
| six-head CNN, SGD, MGDA-GN | 0.664 [0.651, 0.678] | 0.777 [0.750, 0.805] | 0.625 [0.610, 0.640] | 0.417 [0.405, 0.431] | 0.543 [0.527, 0.560] |
| six-head CNN, SGD, MGDA-LN | 0.705 [0.693, 0.717] | 0.648 [0.617, 0.676] | 0.725 [0.713, 0.739] | 0.449 [0.432, 0.464] | 0.530 [0.510, 0.550] |
| six-head CNN, SGD, MGDA-LGN | 0.662 [0.644, 0.678] | 0.699 [0.668, 0.730] | 0.650 [0.629, 0.668] | 0.408 [0.389, 0.424] | 0.515 [0.494, 0.534] |
| six-head CNN, SGD, SVD-PGA | 0.649 [0.636, 0.663] | 0.852 [0.820, 0.883] | 0.580 [0.565, 0.594] | 0.411 [0.399, 0.424] | 0.555 [0.538, 0.571] |
| six-head CNN, SGD, OSNMF-PGA | 0.695 [0.682, 0.709] | 0.816 [0.785, 0.848] | 0.654 [0.639, 0.668] | 0.448 [0.435, 0.464] | 0.579 [0.561, 0.598] |
| six-head CNN, SGD, UPGrad | 0.708 [0.697, 0.719] | 0.766 [0.742, 0.789] | 0.689 [0.675, 0.702] | 0.459 [0.447, 0.471] | 0.574 [0.560, 0.588] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 71 | 253 | 489 |
| six-head CNN, SGD, MGDA | 163 | 93 | 272 | 470 |
| six-head CNN, SGD, MGDA-GN | 199 | 57 | 278 | 464 |
| six-head CNN, SGD, MGDA-LN | 166 | 90 | 204 | 538 |
| six-head CNN, SGD, MGDA-LGN | 179 | 77 | 260 | 482 |
| six-head CNN, SGD, SVD-PGA | 218 | 38 | 312 | 430 |
| six-head CNN, SGD, OSNMF-PGA | 209 | 47 | 257 | 485 |
| six-head CNN, SGD, UPGrad | 196 | 60 | 231 | 511 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.690 [0.676, 0.703] | 0.661 [0.645, 0.677] | 0.742 [0.720, 0.765] | 0.819 [0.806, 0.832] | 0.732 [0.719, 0.744] |
| six-head CNN, SGD, MGDA | 0.690 [0.681, 0.698] | 0.667 [0.656, 0.677] | 0.731 [0.715, 0.748] | 0.814 [0.804, 0.823] | 0.733 [0.725, 0.741] |
| six-head CNN, SGD, MGDA-GN | 0.677 [0.666, 0.688] | 0.656 [0.645, 0.669] | 0.715 [0.693, 0.734] | 0.802 [0.790, 0.814] | 0.722 [0.712, 0.732] |
| six-head CNN, SGD, MGDA-LN | 0.628 [0.612, 0.644] | 0.551 [0.531, 0.571] | 0.765 [0.740, 0.789] | 0.805 [0.789, 0.823] | 0.654 [0.636, 0.672] |
| six-head CNN, SGD, MGDA-LGN | 0.689 [0.679, 0.699] | 0.647 [0.633, 0.659] | 0.765 [0.748, 0.781] | 0.829 [0.819, 0.839] | 0.727 [0.716, 0.737] |
| six-head CNN, SGD, SVD-PGA | 0.671 [0.657, 0.684] | 0.641 [0.625, 0.656] | 0.726 [0.704, 0.751] | 0.805 [0.791, 0.820] | 0.713 [0.700, 0.726] |
| six-head CNN, SGD, OSNMF-PGA | 0.673 [0.661, 0.686] | 0.683 [0.667, 0.699] | 0.657 [0.637, 0.676] | 0.778 [0.768, 0.789] | 0.727 [0.715, 0.739] |
| six-head CNN, SGD, UPGrad | 0.687 [0.678, 0.697] | 0.650 [0.639, 0.661] | 0.753 [0.737, 0.770] | 0.823 [0.813, 0.833] | 0.726 [0.717, 0.735] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 421 | 216 | 93 | 268 |
| six-head CNN, SGD, MGDA | 425 | 212 | 97 | 264 |
| six-head CNN, SGD, MGDA-GN | 418 | 219 | 103 | 258 |
| six-head CNN, SGD, MGDA-LN | 351 | 286 | 85 | 276 |
| six-head CNN, SGD, MGDA-LGN | 412 | 225 | 85 | 276 |
| six-head CNN, SGD, SVD-PGA | 408 | 229 | 99 | 262 |
| six-head CNN, SGD, OSNMF-PGA | 435 | 202 | 124 | 237 |
| six-head CNN, SGD, UPGrad | 414 | 223 | 89 | 272 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.603 [0.587, 0.619] | 0.465 [0.442, 0.487] | 0.759 [0.736, 0.781] | 0.684 [0.661, 0.707] | 0.553 [0.533, 0.574] |
| six-head CNN, SGD, MGDA | 0.599 [0.587, 0.611] | 0.465 [0.447, 0.480] | 0.750 [0.733, 0.767] | 0.676 [0.660, 0.694] | 0.551 [0.536, 0.565] |
| six-head CNN, SGD, MGDA-GN | 0.586 [0.572, 0.599] | 0.455 [0.437, 0.472] | 0.733 [0.713, 0.753] | 0.657 [0.637, 0.678] | 0.537 [0.521, 0.554] |
| six-head CNN, SGD, MGDA-LN | 0.561 [0.544, 0.579] | 0.369 [0.343, 0.391] | 0.778 [0.753, 0.804] | 0.652 [0.622, 0.682] | 0.471 [0.445, 0.495] |
| six-head CNN, SGD, MGDA-LGN | 0.602 [0.590, 0.615] | 0.439 [0.419, 0.460] | 0.784 [0.767, 0.801] | 0.696 [0.677, 0.714] | 0.539 [0.521, 0.557] |
| six-head CNN, SGD, SVD-PGA | 0.583 [0.567, 0.599] | 0.442 [0.419, 0.465] | 0.741 [0.719, 0.764] | 0.658 [0.634, 0.682] | 0.529 [0.508, 0.550] |
| six-head CNN, SGD, OSNMF-PGA | 0.583 [0.567, 0.599] | 0.505 [0.482, 0.528] | 0.670 [0.651, 0.690] | 0.633 [0.616, 0.651] | 0.562 [0.542, 0.581] |
| six-head CNN, SGD, UPGrad | 0.596 [0.584, 0.610] | 0.439 [0.422, 0.457] | 0.773 [0.756, 0.790] | 0.685 [0.667, 0.704] | 0.535 [0.519, 0.553] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 184 | 212 | 85 | 267 |
| six-head CNN, SGD, MGDA | 184 | 212 | 88 | 264 |
| six-head CNN, SGD, MGDA-GN | 180 | 216 | 94 | 258 |
| six-head CNN, SGD, MGDA-LN | 146 | 250 | 78 | 274 |
| six-head CNN, SGD, MGDA-LGN | 174 | 222 | 76 | 276 |
| six-head CNN, SGD, SVD-PGA | 175 | 221 | 91 | 261 |
| six-head CNN, SGD, OSNMF-PGA | 200 | 196 | 116 | 236 |
| six-head CNN, SGD, UPGrad | 174 | 222 | 80 | 272 |
