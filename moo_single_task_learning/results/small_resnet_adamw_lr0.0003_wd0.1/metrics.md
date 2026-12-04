# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.877 [0.865, 0.889] |
| six-head small ResNet, AdamW, MGDA | 0.863 [0.847, 0.878] |
| six-head small ResNet, AdamW, MGDA-GN | 0.725 [0.706, 0.744] |
| six-head small ResNet, AdamW, MGDA-LN | 0.814 [0.800, 0.827] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.873 [0.856, 0.889] |
| six-head small ResNet, AdamW, SVD-PGA | 0.817 [0.800, 0.834] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.804 [0.787, 0.820] |
| six-head small ResNet, AdamW, UPGrad | 0.890 [0.878, 0.902] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.911 | 0.934 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.820 | 0.847 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.992 | 0.858 |
| six-head small ResNet, AdamW, LS | Vidal | 0.784 | 0.871 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.883 | 1.000 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.880 | 0.780 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.940 | 0.911 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.748 | 0.782 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.649 | 0.890 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.536 | 0.876 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.944 | 0.674 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.772 | 0.615 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.794 | 1.000 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.792 | 0.815 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.988 | 0.684 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.680 | 0.863 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.935 | 0.987 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.824 | 0.808 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.972 | 0.890 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.760 | 0.809 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.879 | 0.940 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.788 | 0.735 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.968 | 0.927 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.632 | 0.667 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.875 | 0.848 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.644 | 0.870 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.992 | 0.770 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.704 | 0.749 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.935 | 0.967 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.840 | 0.814 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.984 | 0.914 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.800 | 0.866 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 226 | 0 | 15 | 7 |
| six-head small ResNet, AdamW, LS | Cab Franc | 2 | 205 | 22 | 21 |
| six-head small ResNet, AdamW, LS | Chardonnay | 1 | 0 | 248 | 1 |
| six-head small ResNet, AdamW, LS | Vidal | 13 | 37 | 4 | 196 |
| six-head small ResNet, AdamW, MGDA | Baco | 219 | 1 | 19 | 9 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 220 | 2 | 28 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 0 | 235 | 15 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0 | 61 | 2 | 187 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 161 | 0 | 35 | 52 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0 | 134 | 53 | 63 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 1 | 7 | 236 | 6 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 19 | 12 | 26 | 193 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 197 | 0 | 37 | 14 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0 | 198 | 42 | 10 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0 | 45 | 35 | 170 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 232 | 0 | 0 | 16 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 206 | 20 | 24 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 1 | 1 | 243 | 5 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 2 | 48 | 10 | 190 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 218 | 1 | 9 | 20 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0 | 197 | 2 | 51 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 14 | 70 | 8 | 158 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 217 | 0 | 7 | 24 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 2 | 161 | 54 | 33 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0 | 0 | 248 | 2 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 37 | 24 | 13 | 176 |
| six-head small ResNet, AdamW, UPGrad | Baco | 232 | 0 | 12 | 4 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 4 | 210 | 11 | 25 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 1 | 1 | 246 | 2 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 3 | 47 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.592 [0.576, 0.608] | 0.686 [0.655, 0.722] | 0.544 [0.525, 0.560] | 0.438 [0.422, 0.453] | 0.534 [0.514, 0.554] |
| six-head small ResNet, AdamW, MGDA | 0.545 [0.528, 0.563] | 0.557 [0.522, 0.592] | 0.540 [0.517, 0.560] | 0.385 [0.366, 0.403] | 0.455 [0.432, 0.478] |
| six-head small ResNet, AdamW, MGDA-GN | 0.549 [0.539, 0.560] | 0.702 [0.682, 0.718] | 0.471 [0.458, 0.483] | 0.407 [0.398, 0.416] | 0.515 [0.503, 0.526] |
| six-head small ResNet, AdamW, MGDA-LN | 0.549 [0.532, 0.567] | 0.820 [0.788, 0.851] | 0.410 [0.389, 0.430] | 0.418 [0.406, 0.431] | 0.554 [0.536, 0.571] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.476 [0.461, 0.491] | 0.780 [0.757, 0.804] | 0.318 [0.298, 0.339] | 0.372 [0.362, 0.381] | 0.504 [0.491, 0.516] |
| six-head small ResNet, AdamW, SVD-PGA | 0.598 [0.578, 0.618] | 0.753 [0.718, 0.788] | 0.517 [0.493, 0.542] | 0.447 [0.430, 0.464] | 0.561 [0.540, 0.581] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.604 [0.586, 0.623] | 0.573 [0.541, 0.604] | 0.621 [0.596, 0.643] | 0.438 [0.418, 0.459] | 0.497 [0.473, 0.519] |
| six-head small ResNet, AdamW, UPGrad | 0.611 [0.594, 0.630] | 0.765 [0.733, 0.800] | 0.531 [0.509, 0.554] | 0.458 [0.443, 0.474] | 0.573 [0.554, 0.592] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 175 | 80 | 225 | 268 |
| six-head small ResNet, AdamW, MGDA | 142 | 113 | 227 | 266 |
| six-head small ResNet, AdamW, MGDA-GN | 179 | 76 | 261 | 232 |
| six-head small ResNet, AdamW, MGDA-LN | 209 | 46 | 291 | 202 |
| six-head small ResNet, AdamW, MGDA-LGN | 199 | 56 | 336 | 157 |
| six-head small ResNet, AdamW, SVD-PGA | 192 | 63 | 238 | 255 |
| six-head small ResNet, AdamW, OSNMF-PGA | 146 | 109 | 187 | 306 |
| six-head small ResNet, AdamW, UPGrad | 195 | 60 | 231 | 262 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.627 [0.610, 0.644] | 0.684 [0.648, 0.719] | 0.608 [0.588, 0.627] | 0.376 [0.359, 0.392] | 0.485 [0.463, 0.506] |
| six-head small ResNet, AdamW, MGDA | 0.601 [0.584, 0.617] | 0.555 [0.520, 0.590] | 0.617 [0.600, 0.636] | 0.333 [0.316, 0.351] | 0.416 [0.394, 0.439] |
| six-head small ResNet, AdamW, MGDA-GN | 0.606 [0.591, 0.620] | 0.699 [0.680, 0.715] | 0.574 [0.555, 0.592] | 0.362 [0.350, 0.373] | 0.477 [0.464, 0.489] |
| six-head small ResNet, AdamW, MGDA-LN | 0.621 [0.605, 0.637] | 0.816 [0.785, 0.848] | 0.554 [0.535, 0.573] | 0.387 [0.373, 0.400] | 0.525 [0.507, 0.543] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.519 [0.502, 0.536] | 0.781 [0.758, 0.805] | 0.429 [0.408, 0.450] | 0.321 [0.311, 0.331] | 0.455 [0.442, 0.468] |
| six-head small ResNet, AdamW, SVD-PGA | 0.668 [0.650, 0.686] | 0.750 [0.715, 0.785] | 0.640 [0.620, 0.660] | 0.418 [0.401, 0.436] | 0.537 [0.516, 0.558] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.674 [0.657, 0.690] | 0.570 [0.539, 0.602] | 0.710 [0.691, 0.729] | 0.404 [0.384, 0.425] | 0.473 [0.450, 0.496] |
| six-head small ResNet, AdamW, UPGrad | 0.686 [0.670, 0.700] | 0.762 [0.730, 0.793] | 0.660 [0.642, 0.677] | 0.436 [0.420, 0.451] | 0.555 [0.535, 0.573] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 175 | 81 | 291 | 451 |
| six-head small ResNet, AdamW, MGDA | 142 | 114 | 284 | 458 |
| six-head small ResNet, AdamW, MGDA-GN | 179 | 77 | 316 | 426 |
| six-head small ResNet, AdamW, MGDA-LN | 209 | 47 | 331 | 411 |
| six-head small ResNet, AdamW, MGDA-LGN | 200 | 56 | 424 | 318 |
| six-head small ResNet, AdamW, SVD-PGA | 192 | 64 | 267 | 475 |
| six-head small ResNet, AdamW, OSNMF-PGA | 146 | 110 | 215 | 527 |
| six-head small ResNet, AdamW, UPGrad | 195 | 61 | 252 | 490 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.691 [0.678, 0.703] | 0.691 [0.675, 0.706] | 0.693 [0.670, 0.712] | 0.799 [0.787, 0.810] | 0.741 [0.729, 0.752] |
| six-head small ResNet, AdamW, MGDA | 0.691 [0.676, 0.706] | 0.692 [0.673, 0.711] | 0.690 [0.665, 0.715] | 0.797 [0.783, 0.811] | 0.741 [0.727, 0.755] |
| six-head small ResNet, AdamW, MGDA-GN | 0.646 [0.631, 0.660] | 0.578 [0.559, 0.595] | 0.767 [0.740, 0.792] | 0.814 [0.796, 0.832] | 0.676 [0.661, 0.690] |
| six-head small ResNet, AdamW, MGDA-LN | 0.646 [0.632, 0.659] | 0.575 [0.556, 0.593] | 0.773 [0.751, 0.792] | 0.817 [0.802, 0.831] | 0.675 [0.659, 0.689] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.652 [0.637, 0.667] | 0.575 [0.556, 0.595] | 0.789 [0.765, 0.814] | 0.828 [0.810, 0.846] | 0.678 [0.662, 0.695] |
| six-head small ResNet, AdamW, SVD-PGA | 0.660 [0.644, 0.676] | 0.651 [0.631, 0.672] | 0.676 [0.648, 0.706] | 0.780 [0.764, 0.796] | 0.710 [0.695, 0.725] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.696 [0.680, 0.711] | 0.721 [0.702, 0.739] | 0.654 [0.626, 0.681] | 0.786 [0.771, 0.800] | 0.752 [0.738, 0.765] |
| six-head small ResNet, AdamW, UPGrad | 0.693 [0.680, 0.705] | 0.760 [0.746, 0.774] | 0.576 [0.551, 0.601] | 0.760 [0.748, 0.771] | 0.760 [0.749, 0.770] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 440 | 197 | 111 | 250 |
| six-head small ResNet, AdamW, MGDA | 441 | 196 | 112 | 249 |
| six-head small ResNet, AdamW, MGDA-GN | 368 | 269 | 84 | 277 |
| six-head small ResNet, AdamW, MGDA-LN | 366 | 271 | 82 | 279 |
| six-head small ResNet, AdamW, MGDA-LGN | 366 | 271 | 76 | 285 |
| six-head small ResNet, AdamW, SVD-PGA | 415 | 222 | 117 | 244 |
| six-head small ResNet, AdamW, OSNMF-PGA | 459 | 178 | 125 | 236 |
| six-head small ResNet, AdamW, UPGrad | 484 | 153 | 153 | 208 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.603 [0.587, 0.619] | 0.508 [0.485, 0.530] | 0.710 [0.690, 0.733] | 0.663 [0.644, 0.683] | 0.575 [0.556, 0.595] |
| six-head small ResNet, AdamW, MGDA | 0.604 [0.586, 0.623] | 0.513 [0.485, 0.540] | 0.707 [0.682, 0.733] | 0.663 [0.641, 0.686] | 0.578 [0.556, 0.602] |
| six-head small ResNet, AdamW, MGDA-GN | 0.549 [0.531, 0.567] | 0.341 [0.316, 0.366] | 0.784 [0.756, 0.810] | 0.640 [0.604, 0.671] | 0.445 [0.418, 0.470] |
| six-head small ResNet, AdamW, MGDA-LN | 0.564 [0.548, 0.579] | 0.364 [0.341, 0.386] | 0.790 [0.767, 0.810] | 0.661 [0.634, 0.686] | 0.469 [0.445, 0.492] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.559 [0.539, 0.579] | 0.336 [0.308, 0.364] | 0.810 [0.781, 0.835] | 0.665 [0.629, 0.701] | 0.446 [0.416, 0.475] |
| six-head small ResNet, AdamW, SVD-PGA | 0.567 [0.545, 0.588] | 0.457 [0.427, 0.490] | 0.690 [0.665, 0.719] | 0.624 [0.598, 0.652] | 0.528 [0.500, 0.555] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.611 [0.592, 0.631] | 0.561 [0.533, 0.588] | 0.668 [0.639, 0.696] | 0.655 [0.632, 0.678] | 0.604 [0.583, 0.627] |
| six-head small ResNet, AdamW, UPGrad | 0.603 [0.586, 0.619] | 0.614 [0.591, 0.636] | 0.591 [0.565, 0.616] | 0.628 [0.611, 0.643] | 0.621 [0.603, 0.637] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 201 | 195 | 102 | 250 |
| six-head small ResNet, AdamW, MGDA | 203 | 193 | 103 | 249 |
| six-head small ResNet, AdamW, MGDA-GN | 135 | 261 | 76 | 276 |
| six-head small ResNet, AdamW, MGDA-LN | 144 | 252 | 74 | 278 |
| six-head small ResNet, AdamW, MGDA-LGN | 133 | 263 | 67 | 285 |
| six-head small ResNet, AdamW, SVD-PGA | 181 | 215 | 109 | 243 |
| six-head small ResNet, AdamW, OSNMF-PGA | 222 | 174 | 117 | 235 |
| six-head small ResNet, AdamW, UPGrad | 243 | 153 | 144 | 208 |
