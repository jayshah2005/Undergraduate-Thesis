# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.898 [0.887, 0.908] |
| six-head small ResNet, AdamW, MGDA | 0.866 [0.850, 0.880] |
| six-head small ResNet, AdamW, MGDA-GN | 0.794 [0.778, 0.810] |
| six-head small ResNet, AdamW, MGDA-LN | 0.859 [0.843, 0.874] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.862 [0.845, 0.879] |
| six-head small ResNet, AdamW, SVD-PGA | 0.781 [0.765, 0.797] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.859 [0.845, 0.873] |
| six-head small ResNet, AdamW, UPGrad | 0.882 [0.870, 0.894] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.976 | 0.917 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.828 | 0.873 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.992 | 0.895 |
| six-head small ResNet, AdamW, LS | Vidal | 0.796 | 0.905 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.940 | 1.000 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.860 | 0.779 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.940 | 0.933 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.724 | 0.764 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.750 | 0.894 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.808 | 0.842 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.944 | 0.688 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.672 | 0.812 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.903 | 0.991 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.756 | 0.784 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.988 | 0.892 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.788 | 0.776 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.855 | 1.000 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.768 | 0.873 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.944 | 0.904 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.880 | 0.721 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.778 | 0.995 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.792 | 0.664 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.964 | 0.834 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.588 | 0.677 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.863 | 0.968 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.792 | 0.857 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.940 | 0.870 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.840 | 0.761 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.919 | 0.974 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.832 | 0.809 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.988 | 0.879 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.788 | 0.872 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 242 | 0 | 4 | 2 |
| six-head small ResNet, AdamW, LS | Cab Franc | 1 | 207 | 24 | 18 |
| six-head small ResNet, AdamW, LS | Chardonnay | 1 | 0 | 248 | 1 |
| six-head small ResNet, AdamW, LS | Vidal | 20 | 30 | 1 | 199 |
| six-head small ResNet, AdamW, MGDA | Baco | 233 | 2 | 6 | 7 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 215 | 0 | 35 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 1 | 235 | 14 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0 | 58 | 11 | 181 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 186 | 0 | 52 | 10 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 1 | 202 | 21 | 26 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 8 | 3 | 236 | 3 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 13 | 35 | 34 | 168 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 224 | 2 | 21 | 1 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 1 | 189 | 6 | 54 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0 | 1 | 247 | 2 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 1 | 49 | 3 | 197 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 212 | 0 | 13 | 23 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 192 | 8 | 50 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 2 | 236 | 12 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0 | 26 | 4 | 220 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 193 | 0 | 24 | 31 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0 | 198 | 16 | 36 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0 | 6 | 241 | 3 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 1 | 94 | 8 | 147 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 214 | 0 | 33 | 1 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0 | 198 | 1 | 51 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0 | 1 | 235 | 14 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 7 | 32 | 1 | 210 |
| six-head small ResNet, AdamW, UPGrad | Baco | 228 | 0 | 12 | 8 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 2 | 208 | 20 | 20 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 2 | 0 | 247 | 1 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 2 | 49 | 2 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.607 [0.591, 0.622] | 0.651 [0.627, 0.675] | 0.584 [0.564, 0.602] | 0.447 [0.432, 0.462] | 0.530 [0.512, 0.547] |
| six-head small ResNet, AdamW, MGDA | 0.615 [0.591, 0.638] | 0.502 [0.459, 0.549] | 0.673 [0.647, 0.700] | 0.443 [0.411, 0.472] | 0.471 [0.435, 0.504] |
| six-head small ResNet, AdamW, MGDA-GN | 0.579 [0.559, 0.598] | 0.616 [0.580, 0.647] | 0.560 [0.537, 0.584] | 0.420 [0.400, 0.439] | 0.499 [0.475, 0.521] |
| six-head small ResNet, AdamW, MGDA-LN | 0.557 [0.540, 0.574] | 0.761 [0.729, 0.792] | 0.452 [0.434, 0.471] | 0.418 [0.405, 0.431] | 0.540 [0.522, 0.556] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.547 [0.529, 0.564] | 0.784 [0.753, 0.816] | 0.424 [0.404, 0.446] | 0.413 [0.400, 0.427] | 0.541 [0.523, 0.559] |
| six-head small ResNet, AdamW, SVD-PGA | 0.552 [0.535, 0.570] | 0.631 [0.604, 0.659] | 0.511 [0.489, 0.535] | 0.400 [0.385, 0.416] | 0.490 [0.471, 0.508] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.584 [0.572, 0.596] | 0.671 [0.651, 0.686] | 0.540 [0.523, 0.556] | 0.430 [0.419, 0.440] | 0.524 [0.511, 0.536] |
| six-head small ResNet, AdamW, UPGrad | 0.583 [0.570, 0.595] | 0.718 [0.690, 0.741] | 0.513 [0.499, 0.527] | 0.433 [0.421, 0.444] | 0.540 [0.524, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 166 | 89 | 205 | 288 |
| six-head small ResNet, AdamW, MGDA | 128 | 127 | 161 | 332 |
| six-head small ResNet, AdamW, MGDA-GN | 157 | 98 | 217 | 276 |
| six-head small ResNet, AdamW, MGDA-LN | 194 | 61 | 270 | 223 |
| six-head small ResNet, AdamW, MGDA-LGN | 200 | 55 | 284 | 209 |
| six-head small ResNet, AdamW, SVD-PGA | 161 | 94 | 241 | 252 |
| six-head small ResNet, AdamW, OSNMF-PGA | 171 | 84 | 227 | 266 |
| six-head small ResNet, AdamW, UPGrad | 183 | 72 | 240 | 253 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.622 [0.606, 0.638] | 0.648 [0.625, 0.672] | 0.613 [0.593, 0.632] | 0.366 [0.352, 0.381] | 0.468 [0.451, 0.485] |
| six-head small ResNet, AdamW, MGDA | 0.647 [0.627, 0.667] | 0.500 [0.457, 0.543] | 0.698 [0.677, 0.721] | 0.364 [0.338, 0.390] | 0.421 [0.390, 0.452] |
| six-head small ResNet, AdamW, MGDA-GN | 0.622 [0.605, 0.639] | 0.613 [0.578, 0.645] | 0.625 [0.606, 0.644] | 0.361 [0.343, 0.379] | 0.454 [0.432, 0.476] |
| six-head small ResNet, AdamW, MGDA-LN | 0.616 [0.604, 0.629] | 0.758 [0.727, 0.789] | 0.567 [0.555, 0.580] | 0.377 [0.365, 0.389] | 0.503 [0.487, 0.520] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.610 [0.593, 0.627] | 0.781 [0.746, 0.816] | 0.551 [0.532, 0.571] | 0.375 [0.361, 0.390] | 0.507 [0.488, 0.526] |
| six-head small ResNet, AdamW, SVD-PGA | 0.626 [0.609, 0.642] | 0.629 [0.601, 0.656] | 0.625 [0.604, 0.646] | 0.367 [0.350, 0.382] | 0.463 [0.444, 0.482] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.673 [0.661, 0.684] | 0.668 [0.648, 0.684] | 0.675 [0.662, 0.689] | 0.415 [0.403, 0.427] | 0.512 [0.499, 0.524] |
| six-head small ResNet, AdamW, UPGrad | 0.661 [0.648, 0.674] | 0.715 [0.688, 0.742] | 0.643 [0.628, 0.658] | 0.408 [0.395, 0.422] | 0.520 [0.503, 0.536] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 166 | 90 | 287 | 455 |
| six-head small ResNet, AdamW, MGDA | 128 | 128 | 224 | 518 |
| six-head small ResNet, AdamW, MGDA-GN | 157 | 99 | 278 | 464 |
| six-head small ResNet, AdamW, MGDA-LN | 194 | 62 | 321 | 421 |
| six-head small ResNet, AdamW, MGDA-LGN | 200 | 56 | 333 | 409 |
| six-head small ResNet, AdamW, SVD-PGA | 161 | 95 | 278 | 464 |
| six-head small ResNet, AdamW, OSNMF-PGA | 171 | 85 | 241 | 501 |
| six-head small ResNet, AdamW, UPGrad | 183 | 73 | 265 | 477 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.640 [0.624, 0.656] | 0.603 [0.582, 0.623] | 0.706 [0.679, 0.731] | 0.784 [0.767, 0.800] | 0.681 [0.665, 0.697] |
| six-head small ResNet, AdamW, MGDA | 0.670 [0.654, 0.686] | 0.667 [0.645, 0.689] | 0.676 [0.651, 0.701] | 0.784 [0.771, 0.799] | 0.721 [0.705, 0.736] |
| six-head small ResNet, AdamW, MGDA-GN | 0.669 [0.652, 0.685] | 0.659 [0.639, 0.678] | 0.687 [0.657, 0.715] | 0.788 [0.772, 0.803] | 0.718 [0.702, 0.733] |
| six-head small ResNet, AdamW, MGDA-LN | 0.670 [0.654, 0.686] | 0.620 [0.600, 0.639] | 0.759 [0.731, 0.784] | 0.820 [0.801, 0.837] | 0.706 [0.691, 0.722] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.630 [0.614, 0.646] | 0.556 [0.535, 0.576] | 0.762 [0.737, 0.784] | 0.805 [0.788, 0.822] | 0.657 [0.640, 0.675] |
| six-head small ResNet, AdamW, SVD-PGA | 0.682 [0.667, 0.697] | 0.697 [0.678, 0.716] | 0.657 [0.632, 0.681] | 0.782 [0.768, 0.795] | 0.737 [0.723, 0.750] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.630 [0.616, 0.645] | 0.548 [0.529, 0.567] | 0.776 [0.751, 0.801] | 0.812 [0.795, 0.830] | 0.654 [0.638, 0.670] |
| six-head small ResNet, AdamW, UPGrad | 0.677 [0.664, 0.690] | 0.653 [0.636, 0.669] | 0.720 [0.698, 0.745] | 0.805 [0.792, 0.818] | 0.721 [0.708, 0.733] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 384 | 253 | 106 | 255 |
| six-head small ResNet, AdamW, MGDA | 425 | 212 | 117 | 244 |
| six-head small ResNet, AdamW, MGDA-GN | 420 | 217 | 113 | 248 |
| six-head small ResNet, AdamW, MGDA-LN | 395 | 242 | 87 | 274 |
| six-head small ResNet, AdamW, MGDA-LGN | 354 | 283 | 86 | 275 |
| six-head small ResNet, AdamW, SVD-PGA | 444 | 193 | 124 | 237 |
| six-head small ResNet, AdamW, OSNMF-PGA | 349 | 288 | 81 | 280 |
| six-head small ResNet, AdamW, UPGrad | 416 | 221 | 101 | 260 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.551 [0.531, 0.571] | 0.402 [0.374, 0.429] | 0.719 [0.690, 0.744] | 0.616 [0.587, 0.645] | 0.486 [0.459, 0.511] |
| six-head small ResNet, AdamW, MGDA | 0.592 [0.572, 0.612] | 0.505 [0.475, 0.533] | 0.690 [0.665, 0.716] | 0.647 [0.624, 0.671] | 0.567 [0.542, 0.592] |
| six-head small ResNet, AdamW, MGDA-GN | 0.580 [0.560, 0.602] | 0.472 [0.442, 0.500] | 0.702 [0.670, 0.730] | 0.640 [0.614, 0.668] | 0.544 [0.517, 0.568] |
| six-head small ResNet, AdamW, MGDA-LN | 0.578 [0.556, 0.599] | 0.402 [0.371, 0.432] | 0.776 [0.744, 0.804] | 0.668 [0.634, 0.703] | 0.502 [0.472, 0.531] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.541 [0.523, 0.559] | 0.331 [0.303, 0.359] | 0.778 [0.753, 0.801] | 0.627 [0.593, 0.659] | 0.433 [0.403, 0.461] |
| six-head small ResNet, AdamW, SVD-PGA | 0.603 [0.584, 0.622] | 0.543 [0.518, 0.571] | 0.670 [0.645, 0.696] | 0.650 [0.629, 0.671] | 0.591 [0.569, 0.613] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.531 [0.513, 0.549] | 0.301 [0.275, 0.328] | 0.790 [0.764, 0.815] | 0.617 [0.583, 0.651] | 0.404 [0.376, 0.432] |
| six-head small ResNet, AdamW, UPGrad | 0.588 [0.571, 0.606] | 0.455 [0.429, 0.480] | 0.739 [0.719, 0.761] | 0.662 [0.639, 0.686] | 0.539 [0.516, 0.562] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 159 | 237 | 99 | 253 |
| six-head small ResNet, AdamW, MGDA | 200 | 196 | 109 | 243 |
| six-head small ResNet, AdamW, MGDA-GN | 187 | 209 | 105 | 247 |
| six-head small ResNet, AdamW, MGDA-LN | 159 | 237 | 79 | 273 |
| six-head small ResNet, AdamW, MGDA-LGN | 131 | 265 | 78 | 274 |
| six-head small ResNet, AdamW, SVD-PGA | 215 | 181 | 116 | 236 |
| six-head small ResNet, AdamW, OSNMF-PGA | 119 | 277 | 74 | 278 |
| six-head small ResNet, AdamW, UPGrad | 180 | 216 | 92 | 260 |
