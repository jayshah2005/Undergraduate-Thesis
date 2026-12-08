# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.901 [0.889, 0.913] |
| six-head small ResNet, SGD, MGDA | 0.869 [0.854, 0.883] |
| six-head small ResNet, SGD, MGDA-GN | 0.874 [0.859, 0.889] |
| six-head small ResNet, SGD, MGDA-LN | 0.827 [0.811, 0.842] |
| six-head small ResNet, SGD, MGDA-LGN | 0.895 [0.881, 0.909] |
| six-head small ResNet, SGD, SVD-PGA | 0.901 [0.888, 0.913] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.890 [0.876, 0.903] |
| six-head small ResNet, SGD, UPGrad | 0.899 [0.886, 0.911] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.960 | 0.937 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.848 | 0.938 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.992 | 0.844 |
| six-head small ResNet, SGD, LS | Vidal | 0.804 | 0.897 |
| six-head small ResNet, SGD, MGDA | Baco | 1.000 | 0.976 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.752 | 0.787 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.948 | 0.983 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.776 | 0.735 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.976 | 1.000 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.904 | 0.713 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.932 | 0.975 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.684 | 0.855 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.944 | 0.890 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.676 | 0.837 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.932 | 0.889 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.756 | 0.697 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.907 | 0.966 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.868 | 0.851 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.984 | 0.939 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.820 | 0.827 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.964 | 0.996 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.884 | 0.810 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.960 | 0.960 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.796 | 0.847 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.899 | 0.996 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.900 | 0.812 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.964 | 0.934 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.796 | 0.833 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.980 | 0.938 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.876 | 0.849 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.956 | 0.988 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.784 | 0.820 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 238 | 0 | 9 | 1 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 212 | 18 | 20 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 0 | 248 | 2 |
| six-head small ResNet, SGD, LS | Vidal | 16 | 14 | 19 | 201 |
| six-head small ResNet, SGD, MGDA | Baco | 248 | 0 | 0 | 0 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 188 | 4 | 58 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 1 | 237 | 12 |
| six-head small ResNet, SGD, MGDA | Vidal | 6 | 50 | 0 | 194 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 242 | 0 | 4 | 2 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 226 | 2 | 22 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 12 | 233 | 5 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0 | 79 | 0 | 171 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 234 | 0 | 2 | 12 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 7 | 169 | 21 | 53 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 0 | 233 | 17 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 22 | 33 | 6 | 189 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 225 | 0 | 10 | 13 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 217 | 6 | 27 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 1 | 0 | 246 | 3 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 7 | 38 | 0 | 205 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 239 | 0 | 3 | 6 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 221 | 7 | 22 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 2 | 240 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 1 | 50 | 0 | 199 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 223 | 0 | 14 | 11 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 225 | 3 | 22 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 241 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 50 | 0 | 199 |
| six-head small ResNet, SGD, UPGrad | Baco | 243 | 0 | 1 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 219 | 1 | 30 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 2 | 239 | 9 |
| six-head small ResNet, SGD, UPGrad | Vidal | 16 | 37 | 1 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.636 [0.623, 0.650] | 0.596 [0.569, 0.620] | 0.657 [0.643, 0.673] | 0.474 [0.458, 0.489] | 0.528 [0.509, 0.545] |
| six-head small ResNet, SGD, MGDA | 0.600 [0.586, 0.615] | 0.627 [0.604, 0.651] | 0.586 [0.566, 0.606] | 0.440 [0.425, 0.454] | 0.517 [0.500, 0.532] |
| six-head small ResNet, SGD, MGDA-GN | 0.598 [0.586, 0.610] | 0.686 [0.667, 0.706] | 0.552 [0.537, 0.566] | 0.442 [0.431, 0.453] | 0.538 [0.525, 0.550] |
| six-head small ResNet, SGD, MGDA-LN | 0.586 [0.574, 0.599] | 0.624 [0.604, 0.643] | 0.566 [0.550, 0.582] | 0.426 [0.414, 0.439] | 0.506 [0.492, 0.519] |
| six-head small ResNet, SGD, MGDA-LGN | 0.579 [0.560, 0.598] | 0.737 [0.706, 0.769] | 0.497 [0.473, 0.519] | 0.431 [0.416, 0.446] | 0.544 [0.525, 0.562] |
| six-head small ResNet, SGD, SVD-PGA | 0.615 [0.600, 0.630] | 0.694 [0.671, 0.718] | 0.574 [0.556, 0.592] | 0.457 [0.444, 0.471] | 0.551 [0.536, 0.567] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.572, 0.610] | 0.733 [0.706, 0.765] | 0.517 [0.493, 0.540] | 0.440 [0.424, 0.455] | 0.550 [0.531, 0.569] |
| six-head small ResNet, SGD, UPGrad | 0.627 [0.611, 0.643] | 0.765 [0.737, 0.788] | 0.556 [0.533, 0.578] | 0.471 [0.456, 0.486] | 0.583 [0.566, 0.599] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 152 | 103 | 169 | 324 |
| six-head small ResNet, SGD, MGDA | 160 | 95 | 204 | 289 |
| six-head small ResNet, SGD, MGDA-GN | 175 | 80 | 221 | 272 |
| six-head small ResNet, SGD, MGDA-LN | 159 | 96 | 214 | 279 |
| six-head small ResNet, SGD, MGDA-LGN | 188 | 67 | 248 | 245 |
| six-head small ResNet, SGD, SVD-PGA | 177 | 78 | 210 | 283 |
| six-head small ResNet, SGD, OSNMF-PGA | 187 | 68 | 238 | 255 |
| six-head small ResNet, SGD, UPGrad | 195 | 60 | 219 | 274 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.673 [0.657, 0.689] | 0.594 [0.566, 0.617] | 0.701 [0.682, 0.720] | 0.406 [0.388, 0.425] | 0.483 [0.463, 0.502] |
| six-head small ResNet, SGD, MGDA | 0.680 [0.667, 0.693] | 0.625 [0.602, 0.645] | 0.699 [0.683, 0.716] | 0.418 [0.402, 0.434] | 0.501 [0.483, 0.517] |
| six-head small ResNet, SGD, MGDA-GN | 0.696 [0.687, 0.705] | 0.684 [0.664, 0.703] | 0.701 [0.690, 0.710] | 0.441 [0.430, 0.452] | 0.536 [0.523, 0.548] |
| six-head small ResNet, SGD, MGDA-LN | 0.683 [0.672, 0.693] | 0.621 [0.598, 0.637] | 0.705 [0.693, 0.717] | 0.421 [0.408, 0.433] | 0.502 [0.487, 0.515] |
| six-head small ResNet, SGD, MGDA-LGN | 0.612 [0.594, 0.631] | 0.734 [0.703, 0.766] | 0.570 [0.550, 0.593] | 0.371 [0.356, 0.388] | 0.493 [0.474, 0.512] |
| six-head small ResNet, SGD, SVD-PGA | 0.706 [0.694, 0.717] | 0.691 [0.668, 0.715] | 0.712 [0.698, 0.724] | 0.453 [0.438, 0.466] | 0.547 [0.530, 0.563] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.689 [0.675, 0.702] | 0.730 [0.699, 0.762] | 0.675 [0.660, 0.690] | 0.437 [0.421, 0.452] | 0.547 [0.527, 0.565] |
| six-head small ResNet, SGD, UPGrad | 0.701 [0.686, 0.715] | 0.762 [0.734, 0.789] | 0.681 [0.663, 0.697] | 0.451 [0.435, 0.467] | 0.567 [0.549, 0.584] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 152 | 104 | 222 | 520 |
| six-head small ResNet, SGD, MGDA | 160 | 96 | 223 | 519 |
| six-head small ResNet, SGD, MGDA-GN | 175 | 81 | 222 | 520 |
| six-head small ResNet, SGD, MGDA-LN | 159 | 97 | 219 | 523 |
| six-head small ResNet, SGD, MGDA-LGN | 188 | 68 | 319 | 423 |
| six-head small ResNet, SGD, SVD-PGA | 177 | 79 | 214 | 528 |
| six-head small ResNet, SGD, OSNMF-PGA | 187 | 69 | 241 | 501 |
| six-head small ResNet, SGD, UPGrad | 195 | 61 | 237 | 505 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.678 [0.664, 0.692] | 0.714 [0.699, 0.730] | 0.615 [0.590, 0.640] | 0.766 [0.754, 0.779] | 0.739 [0.727, 0.751] |
| six-head small ResNet, SGD, MGDA | 0.663 [0.651, 0.675] | 0.619 [0.603, 0.634] | 0.742 [0.726, 0.762] | 0.809 [0.798, 0.820] | 0.701 [0.689, 0.713] |
| six-head small ResNet, SGD, MGDA-GN | 0.667 [0.655, 0.679] | 0.633 [0.619, 0.647] | 0.729 [0.706, 0.751] | 0.804 [0.791, 0.818] | 0.708 [0.697, 0.720] |
| six-head small ResNet, SGD, MGDA-LN | 0.667 [0.650, 0.683] | 0.617 [0.598, 0.636] | 0.756 [0.729, 0.784] | 0.817 [0.799, 0.835] | 0.703 [0.687, 0.718] |
| six-head small ResNet, SGD, MGDA-LGN | 0.658 [0.643, 0.672] | 0.617 [0.600, 0.634] | 0.731 [0.709, 0.756] | 0.802 [0.787, 0.817] | 0.697 [0.683, 0.712] |
| six-head small ResNet, SGD, SVD-PGA | 0.661 [0.649, 0.673] | 0.606 [0.592, 0.620] | 0.759 [0.737, 0.781] | 0.816 [0.802, 0.830] | 0.695 [0.684, 0.707] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.675 [0.661, 0.688] | 0.648 [0.634, 0.663] | 0.723 [0.695, 0.748] | 0.805 [0.790, 0.820] | 0.718 [0.706, 0.730] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.653, 0.682] | 0.650 [0.631, 0.669] | 0.701 [0.676, 0.723] | 0.793 [0.779, 0.807] | 0.714 [0.700, 0.728] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 455 | 182 | 139 | 222 |
| six-head small ResNet, SGD, MGDA | 394 | 243 | 93 | 268 |
| six-head small ResNet, SGD, MGDA-GN | 403 | 234 | 98 | 263 |
| six-head small ResNet, SGD, MGDA-LN | 393 | 244 | 88 | 273 |
| six-head small ResNet, SGD, MGDA-LGN | 393 | 244 | 97 | 264 |
| six-head small ResNet, SGD, SVD-PGA | 386 | 251 | 87 | 274 |
| six-head small ResNet, SGD, OSNMF-PGA | 413 | 224 | 100 | 261 |
| six-head small ResNet, SGD, UPGrad | 414 | 223 | 108 | 253 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.588 [0.571, 0.606] | 0.551 [0.525, 0.576] | 0.631 [0.605, 0.656] | 0.626 [0.608, 0.646] | 0.586 [0.567, 0.605] |
| six-head small ResNet, SGD, MGDA | 0.566 [0.549, 0.580] | 0.391 [0.366, 0.414] | 0.761 [0.741, 0.778] | 0.649 [0.625, 0.671] | 0.488 [0.463, 0.511] |
| six-head small ResNet, SGD, MGDA-GN | 0.570 [0.552, 0.584] | 0.412 [0.389, 0.434] | 0.747 [0.722, 0.770] | 0.647 [0.620, 0.671] | 0.503 [0.481, 0.524] |
| six-head small ResNet, SGD, MGDA-LN | 0.575 [0.555, 0.595] | 0.404 [0.374, 0.432] | 0.767 [0.739, 0.793] | 0.661 [0.629, 0.693] | 0.502 [0.473, 0.530] |
| six-head small ResNet, SGD, MGDA-LGN | 0.561 [0.544, 0.580] | 0.396 [0.369, 0.424] | 0.747 [0.722, 0.770] | 0.638 [0.612, 0.665] | 0.489 [0.463, 0.515] |
| six-head small ResNet, SGD, SVD-PGA | 0.561 [0.545, 0.578] | 0.369 [0.348, 0.391] | 0.778 [0.756, 0.798] | 0.652 [0.626, 0.679] | 0.471 [0.450, 0.494] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.579 [0.560, 0.598] | 0.434 [0.409, 0.457] | 0.741 [0.713, 0.770] | 0.654 [0.626, 0.682] | 0.522 [0.498, 0.545] |
| six-head small ResNet, SGD, UPGrad | 0.572 [0.553, 0.591] | 0.442 [0.414, 0.470] | 0.719 [0.696, 0.744] | 0.639 [0.615, 0.663] | 0.522 [0.498, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 218 | 178 | 130 | 222 |
| six-head small ResNet, SGD, MGDA | 155 | 241 | 84 | 268 |
| six-head small ResNet, SGD, MGDA-GN | 163 | 233 | 89 | 263 |
| six-head small ResNet, SGD, MGDA-LN | 160 | 236 | 82 | 270 |
| six-head small ResNet, SGD, MGDA-LGN | 157 | 239 | 89 | 263 |
| six-head small ResNet, SGD, SVD-PGA | 146 | 250 | 78 | 274 |
| six-head small ResNet, SGD, OSNMF-PGA | 172 | 224 | 91 | 261 |
| six-head small ResNet, SGD, UPGrad | 175 | 221 | 99 | 253 |
