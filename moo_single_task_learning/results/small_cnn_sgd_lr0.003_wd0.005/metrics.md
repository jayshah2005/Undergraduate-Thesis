# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.897 [0.883, 0.910] |
| six-head CNN, SGD, MGDA | 0.880 [0.865, 0.894] |
| six-head CNN, SGD, MGDA-GN | 0.864 [0.847, 0.881] |
| six-head CNN, SGD, MGDA-LN | 0.870 [0.855, 0.884] |
| six-head CNN, SGD, MGDA-LGN | 0.871 [0.856, 0.885] |
| six-head CNN, SGD, SVD-PGA | 0.865 [0.849, 0.880] |
| six-head CNN, SGD, OSNMF-PGA | 0.868 [0.851, 0.884] |
| six-head CNN, SGD, UPGrad | 0.892 [0.881, 0.903] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.911 | 0.911 |
| six-head CNN, SGD, LS | Cab Franc | 0.892 | 0.885 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.939 |
| six-head CNN, SGD, LS | Vidal | 0.804 | 0.848 |
| six-head CNN, SGD, MGDA | Baco | 0.996 | 0.996 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.836 | 0.760 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.904 | 0.974 |
| six-head CNN, SGD, MGDA | Vidal | 0.784 | 0.807 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.960 | 0.992 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.756 | 0.811 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.940 | 0.922 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.800 | 0.741 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.952 | 0.884 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.788 | 0.879 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.980 | 0.866 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.760 | 0.848 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.992 | 0.980 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.780 | 0.783 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.972 | 0.927 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.740 | 0.784 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.988 | 0.984 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.724 | 0.797 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.956 | 0.948 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.792 | 0.733 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.992 | 0.996 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.752 | 0.777 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.944 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.776 | 0.755 |
| six-head CNN, SGD, UPGrad | Baco | 0.976 | 0.920 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.812 | 0.875 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.988 | 0.925 |
| six-head CNN, SGD, UPGrad | Vidal | 0.792 | 0.839 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 226 | 0 | 14 | 8 |
| six-head CNN, SGD, LS | Cab Franc | 3 | 223 | 1 | 23 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, LS | Vidal | 19 | 29 | 1 | 201 |
| six-head CNN, SGD, MGDA | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 209 | 3 | 38 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 15 | 226 | 9 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 51 | 2 | 196 |
| six-head CNN, SGD, MGDA-GN | Baco | 238 | 0 | 4 | 6 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 189 | 12 | 49 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 235 | 15 |
| six-head CNN, SGD, MGDA-GN | Vidal | 2 | 44 | 4 | 200 |
| six-head CNN, SGD, MGDA-LN | Baco | 236 | 0 | 11 | 1 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 197 | 23 | 30 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 1 | 1 | 245 | 3 |
| six-head CNN, SGD, MGDA-LN | Vidal | 30 | 26 | 4 | 190 |
| six-head CNN, SGD, MGDA-LGN | Baco | 246 | 0 | 2 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 195 | 11 | 44 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 5 | 54 | 6 | 185 |
| six-head CNN, SGD, SVD-PGA | Baco | 245 | 0 | 1 | 2 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 181 | 10 | 59 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, SVD-PGA | Vidal | 4 | 46 | 2 | 198 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 246 | 0 | 2 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 188 | 11 | 51 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 238 | 12 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 1 | 54 | 1 | 194 |
| six-head CNN, SGD, UPGrad | Baco | 242 | 1 | 0 | 5 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 203 | 17 | 30 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, SGD, UPGrad | Vidal | 21 | 28 | 3 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.575 [0.560, 0.590] | 0.710 [0.686, 0.733] | 0.505 [0.487, 0.521] | 0.426 [0.413, 0.438] | 0.532 [0.517, 0.547] |
| six-head CNN, SGD, MGDA | 0.552 [0.533, 0.571] | 0.725 [0.682, 0.765] | 0.462 [0.444, 0.483] | 0.411 [0.395, 0.427] | 0.525 [0.501, 0.547] |
| six-head CNN, SGD, MGDA-GN | 0.559 [0.544, 0.574] | 0.769 [0.741, 0.796] | 0.450 [0.434, 0.469] | 0.420 [0.408, 0.431] | 0.543 [0.527, 0.558] |
| six-head CNN, SGD, MGDA-LN | 0.591 [0.583, 0.599] | 0.667 [0.647, 0.682] | 0.552 [0.544, 0.560] | 0.435 [0.427, 0.442] | 0.526 [0.515, 0.536] |
| six-head CNN, SGD, MGDA-LGN | 0.575 [0.557, 0.592] | 0.702 [0.671, 0.733] | 0.509 [0.489, 0.529] | 0.425 [0.410, 0.440] | 0.530 [0.510, 0.547] |
| six-head CNN, SGD, SVD-PGA | 0.547 [0.527, 0.567] | 0.749 [0.710, 0.788] | 0.442 [0.422, 0.465] | 0.410 [0.394, 0.426] | 0.530 [0.506, 0.551] |
| six-head CNN, SGD, OSNMF-PGA | 0.587 [0.571, 0.603] | 0.820 [0.788, 0.851] | 0.467 [0.448, 0.485] | 0.443 [0.430, 0.456] | 0.575 [0.557, 0.592] |
| six-head CNN, SGD, UPGrad | 0.631 [0.618, 0.644] | 0.784 [0.761, 0.804] | 0.552 [0.533, 0.570] | 0.475 [0.463, 0.487] | 0.592 [0.578, 0.605] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 181 | 74 | 244 | 249 |
| six-head CNN, SGD, MGDA | 185 | 70 | 265 | 228 |
| six-head CNN, SGD, MGDA-GN | 196 | 59 | 271 | 222 |
| six-head CNN, SGD, MGDA-LN | 170 | 85 | 221 | 272 |
| six-head CNN, SGD, MGDA-LGN | 179 | 76 | 242 | 251 |
| six-head CNN, SGD, SVD-PGA | 191 | 64 | 275 | 218 |
| six-head CNN, SGD, OSNMF-PGA | 209 | 46 | 263 | 230 |
| six-head CNN, SGD, UPGrad | 200 | 55 | 221 | 272 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.678 [0.667, 0.689] | 0.707 [0.684, 0.730] | 0.668 [0.656, 0.681] | 0.424 [0.411, 0.436] | 0.530 [0.515, 0.545] |
| six-head CNN, SGD, MGDA | 0.639 [0.623, 0.656] | 0.723 [0.680, 0.766] | 0.611 [0.594, 0.627] | 0.390 [0.373, 0.408] | 0.507 [0.483, 0.531] |
| six-head CNN, SGD, MGDA-GN | 0.646 [0.632, 0.659] | 0.766 [0.738, 0.793] | 0.605 [0.589, 0.620] | 0.401 [0.387, 0.414] | 0.526 [0.510, 0.543] |
| six-head CNN, SGD, MGDA-LN | 0.651 [0.642, 0.660] | 0.664 [0.645, 0.680] | 0.647 [0.636, 0.658] | 0.394 [0.384, 0.403] | 0.494 [0.483, 0.505] |
| six-head CNN, SGD, MGDA-LGN | 0.657 [0.643, 0.672] | 0.699 [0.668, 0.730] | 0.643 [0.627, 0.660] | 0.403 [0.388, 0.419] | 0.511 [0.494, 0.530] |
| six-head CNN, SGD, SVD-PGA | 0.645 [0.629, 0.662] | 0.746 [0.707, 0.789] | 0.611 [0.594, 0.627] | 0.398 [0.381, 0.415] | 0.519 [0.496, 0.542] |
| six-head CNN, SGD, OSNMF-PGA | 0.676 [0.663, 0.690] | 0.816 [0.785, 0.848] | 0.628 [0.613, 0.643] | 0.431 [0.418, 0.445] | 0.564 [0.546, 0.582] |
| six-head CNN, SGD, UPGrad | 0.721 [0.711, 0.731] | 0.781 [0.758, 0.801] | 0.701 [0.690, 0.713] | 0.474 [0.463, 0.486] | 0.590 [0.576, 0.603] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 181 | 75 | 246 | 496 |
| six-head CNN, SGD, MGDA | 185 | 71 | 289 | 453 |
| six-head CNN, SGD, MGDA-GN | 196 | 60 | 293 | 449 |
| six-head CNN, SGD, MGDA-LN | 170 | 86 | 262 | 480 |
| six-head CNN, SGD, MGDA-LGN | 179 | 77 | 265 | 477 |
| six-head CNN, SGD, SVD-PGA | 191 | 65 | 289 | 453 |
| six-head CNN, SGD, OSNMF-PGA | 209 | 47 | 276 | 466 |
| six-head CNN, SGD, UPGrad | 200 | 56 | 222 | 520 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.683 [0.670, 0.696] | 0.636 [0.620, 0.651] | 0.767 [0.745, 0.792] | 0.828 [0.814, 0.843] | 0.719 [0.706, 0.732] |
| six-head CNN, SGD, MGDA | 0.680 [0.669, 0.692] | 0.650 [0.636, 0.664] | 0.734 [0.715, 0.753] | 0.812 [0.800, 0.823] | 0.722 [0.711, 0.733] |
| six-head CNN, SGD, MGDA-GN | 0.687 [0.677, 0.698] | 0.639 [0.626, 0.651] | 0.773 [0.753, 0.792] | 0.832 [0.820, 0.844] | 0.723 [0.713, 0.733] |
| six-head CNN, SGD, MGDA-LN | 0.666 [0.653, 0.678] | 0.623 [0.606, 0.639] | 0.742 [0.726, 0.759] | 0.810 [0.799, 0.820] | 0.705 [0.691, 0.717] |
| six-head CNN, SGD, MGDA-LGN | 0.694 [0.682, 0.705] | 0.644 [0.628, 0.658] | 0.784 [0.767, 0.803] | 0.840 [0.829, 0.852] | 0.729 [0.717, 0.740] |
| six-head CNN, SGD, SVD-PGA | 0.680 [0.667, 0.693] | 0.634 [0.619, 0.650] | 0.762 [0.740, 0.784] | 0.824 [0.811, 0.838] | 0.717 [0.704, 0.729] |
| six-head CNN, SGD, OSNMF-PGA | 0.681 [0.671, 0.691] | 0.633 [0.619, 0.645] | 0.767 [0.753, 0.781] | 0.828 [0.819, 0.836] | 0.717 [0.707, 0.727] |
| six-head CNN, SGD, UPGrad | 0.679 [0.668, 0.690] | 0.631 [0.617, 0.644] | 0.765 [0.748, 0.784] | 0.825 [0.814, 0.837] | 0.715 [0.704, 0.726] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 405 | 232 | 84 | 277 |
| six-head CNN, SGD, MGDA | 414 | 223 | 96 | 265 |
| six-head CNN, SGD, MGDA-GN | 407 | 230 | 82 | 279 |
| six-head CNN, SGD, MGDA-LN | 397 | 240 | 93 | 268 |
| six-head CNN, SGD, MGDA-LGN | 410 | 227 | 78 | 283 |
| six-head CNN, SGD, SVD-PGA | 404 | 233 | 86 | 275 |
| six-head CNN, SGD, OSNMF-PGA | 403 | 234 | 84 | 277 |
| six-head CNN, SGD, UPGrad | 402 | 235 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.591 [0.574, 0.608] | 0.417 [0.391, 0.442] | 0.787 [0.761, 0.810] | 0.688 [0.660, 0.714] | 0.519 [0.495, 0.542] |
| six-head CNN, SGD, MGDA | 0.588 [0.574, 0.604] | 0.442 [0.419, 0.465] | 0.753 [0.733, 0.773] | 0.668 [0.647, 0.690] | 0.532 [0.511, 0.553] |
| six-head CNN, SGD, MGDA-GN | 0.596 [0.582, 0.611] | 0.422 [0.402, 0.442] | 0.793 [0.773, 0.812] | 0.696 [0.672, 0.718] | 0.525 [0.506, 0.545] |
| six-head CNN, SGD, MGDA-LN | 0.580 [0.566, 0.594] | 0.424 [0.402, 0.447] | 0.756 [0.739, 0.773] | 0.661 [0.641, 0.680] | 0.517 [0.495, 0.537] |
| six-head CNN, SGD, MGDA-LGN | 0.608 [0.594, 0.623] | 0.434 [0.414, 0.455] | 0.804 [0.787, 0.824] | 0.714 [0.692, 0.736] | 0.540 [0.519, 0.560] |
| six-head CNN, SGD, SVD-PGA | 0.590 [0.574, 0.607] | 0.422 [0.396, 0.444] | 0.778 [0.756, 0.801] | 0.682 [0.657, 0.707] | 0.521 [0.498, 0.543] |
| six-head CNN, SGD, OSNMF-PGA | 0.592 [0.582, 0.603] | 0.419 [0.399, 0.437] | 0.787 [0.776, 0.798] | 0.689 [0.673, 0.705] | 0.521 [0.503, 0.538] |
| six-head CNN, SGD, UPGrad | 0.586 [0.572, 0.600] | 0.409 [0.386, 0.432] | 0.784 [0.767, 0.801] | 0.681 [0.660, 0.703] | 0.511 [0.490, 0.532] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 231 | 75 | 277 |
| six-head CNN, SGD, MGDA | 175 | 221 | 87 | 265 |
| six-head CNN, SGD, MGDA-GN | 167 | 229 | 73 | 279 |
| six-head CNN, SGD, MGDA-LN | 168 | 228 | 86 | 266 |
| six-head CNN, SGD, MGDA-LGN | 172 | 224 | 69 | 283 |
| six-head CNN, SGD, SVD-PGA | 167 | 229 | 78 | 274 |
| six-head CNN, SGD, OSNMF-PGA | 166 | 230 | 75 | 277 |
| six-head CNN, SGD, UPGrad | 162 | 234 | 76 | 276 |
