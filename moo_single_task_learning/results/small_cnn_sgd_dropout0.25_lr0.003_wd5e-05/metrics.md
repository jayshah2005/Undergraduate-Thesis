# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.908 [0.897, 0.919] |
| six-head CNN, SGD, MGDA | 0.871 [0.854, 0.887] |
| six-head CNN, SGD, MGDA-GN | 0.882 [0.867, 0.896] |
| six-head CNN, SGD, MGDA-LN | 0.876 [0.862, 0.891] |
| six-head CNN, SGD, MGDA-LGN | 0.875 [0.861, 0.888] |
| six-head CNN, SGD, SVD-PGA | 0.877 [0.862, 0.891] |
| six-head CNN, SGD, OSNMF-PGA | 0.882 [0.868, 0.896] |
| six-head CNN, SGD, UPGrad | 0.928 [0.919, 0.937] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 1.000 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.860 | 0.805 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.996 |
| six-head CNN, SGD, LS | Vidal | 0.792 | 0.835 |
| six-head CNN, SGD, MGDA | Baco | 0.960 | 0.971 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.772 | 0.828 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.964 | 0.923 |
| six-head CNN, SGD, MGDA | Vidal | 0.788 | 0.761 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.996 | 0.980 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.792 | 0.811 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.944 | 0.983 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.796 | 0.760 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.968 | 0.988 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.764 | 0.803 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.968 | 0.972 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.804 | 0.750 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.952 | 0.979 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.820 | 0.810 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.956 | 0.937 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.772 | 0.775 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.968 | 0.984 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.796 | 0.819 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.976 | 0.900 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.768 | 0.800 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 1.000 | 0.980 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.812 | 0.802 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.940 | 0.987 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.776 | 0.764 |
| six-head CNN, SGD, UPGrad | Baco | 0.976 | 1.000 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.968 | 0.812 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.980 | 0.976 |
| six-head CNN, SGD, UPGrad | Vidal | 0.788 | 0.952 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 215 | 1 | 34 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, LS | Vidal | 0 | 52 | 0 | 198 |
| six-head CNN, SGD, MGDA | Baco | 238 | 0 | 7 | 3 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 193 | 6 | 51 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 0 | 241 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 40 | 7 | 197 |
| six-head CNN, SGD, MGDA-GN | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 198 | 3 | 49 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 236 | 14 |
| six-head CNN, SGD, MGDA-GN | Vidal | 5 | 46 | 0 | 199 |
| six-head CNN, SGD, MGDA-LN | Baco | 240 | 0 | 6 | 2 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 191 | 1 | 58 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, SGD, MGDA-LN | Vidal | 3 | 46 | 0 | 201 |
| six-head CNN, SGD, MGDA-LGN | Baco | 236 | 0 | 8 | 4 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 205 | 4 | 41 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 5 | 48 | 4 | 193 |
| six-head CNN, SGD, SVD-PGA | Baco | 240 | 0 | 8 | 0 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 199 | 9 | 42 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, SVD-PGA | Vidal | 4 | 44 | 10 | 192 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 203 | 2 | 45 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 235 | 15 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 5 | 50 | 1 | 194 |
| six-head CNN, SGD, UPGrad | Baco | 242 | 2 | 4 | 0 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 242 | 2 | 6 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 1 | 245 | 4 |
| six-head CNN, SGD, UPGrad | Vidal | 0 | 53 | 0 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.632 [0.619, 0.646] | 0.647 [0.624, 0.671] | 0.625 [0.606, 0.641] | 0.471 [0.457, 0.486] | 0.545 [0.529, 0.562] |
| six-head CNN, SGD, MGDA | 0.583 [0.566, 0.602] | 0.486 [0.455, 0.518] | 0.633 [0.611, 0.655] | 0.407 [0.386, 0.429] | 0.443 [0.420, 0.467] |
| six-head CNN, SGD, MGDA-GN | 0.566 [0.547, 0.584] | 0.757 [0.725, 0.788] | 0.467 [0.444, 0.487] | 0.423 [0.409, 0.438] | 0.543 [0.524, 0.562] |
| six-head CNN, SGD, MGDA-LN | 0.592 [0.578, 0.608] | 0.745 [0.725, 0.765] | 0.513 [0.493, 0.534] | 0.442 [0.430, 0.455] | 0.555 [0.542, 0.569] |
| six-head CNN, SGD, MGDA-LGN | 0.591 [0.571, 0.611] | 0.710 [0.675, 0.745] | 0.529 [0.505, 0.554] | 0.438 [0.421, 0.456] | 0.542 [0.520, 0.563] |
| six-head CNN, SGD, SVD-PGA | 0.579 [0.561, 0.596] | 0.816 [0.780, 0.847] | 0.456 [0.436, 0.479] | 0.437 [0.423, 0.450] | 0.569 [0.550, 0.586] |
| six-head CNN, SGD, OSNMF-PGA | 0.600 [0.584, 0.616] | 0.835 [0.804, 0.863] | 0.479 [0.458, 0.499] | 0.453 [0.440, 0.466] | 0.588 [0.571, 0.604] |
| six-head CNN, SGD, UPGrad | 0.580 [0.564, 0.596] | 0.671 [0.643, 0.694] | 0.533 [0.513, 0.554] | 0.426 [0.412, 0.441] | 0.521 [0.505, 0.538] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 90 | 185 | 308 |
| six-head CNN, SGD, MGDA | 124 | 131 | 181 | 312 |
| six-head CNN, SGD, MGDA-GN | 193 | 62 | 263 | 230 |
| six-head CNN, SGD, MGDA-LN | 190 | 65 | 240 | 253 |
| six-head CNN, SGD, MGDA-LGN | 181 | 74 | 232 | 261 |
| six-head CNN, SGD, SVD-PGA | 208 | 47 | 268 | 225 |
| six-head CNN, SGD, OSNMF-PGA | 213 | 42 | 257 | 236 |
| six-head CNN, SGD, UPGrad | 171 | 84 | 230 | 263 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.716 [0.704, 0.727] | 0.645 [0.621, 0.668] | 0.741 [0.728, 0.755] | 0.462 [0.446, 0.478] | 0.538 [0.522, 0.555] |
| six-head CNN, SGD, MGDA | 0.662 [0.646, 0.677] | 0.484 [0.457, 0.516] | 0.724 [0.705, 0.743] | 0.377 [0.356, 0.398] | 0.424 [0.401, 0.448] |
| six-head CNN, SGD, MGDA-GN | 0.660 [0.645, 0.675] | 0.754 [0.723, 0.789] | 0.628 [0.612, 0.644] | 0.412 [0.397, 0.427] | 0.532 [0.513, 0.552] |
| six-head CNN, SGD, MGDA-LN | 0.684 [0.670, 0.697] | 0.742 [0.723, 0.762] | 0.664 [0.648, 0.681] | 0.433 [0.419, 0.446] | 0.547 [0.532, 0.561] |
| six-head CNN, SGD, MGDA-LGN | 0.660 [0.643, 0.679] | 0.707 [0.672, 0.742] | 0.644 [0.623, 0.667] | 0.407 [0.390, 0.427] | 0.516 [0.495, 0.539] |
| six-head CNN, SGD, SVD-PGA | 0.664 [0.649, 0.679] | 0.812 [0.781, 0.844] | 0.613 [0.596, 0.631] | 0.420 [0.406, 0.435] | 0.554 [0.536, 0.573] |
| six-head CNN, SGD, OSNMF-PGA | 0.690 [0.677, 0.704] | 0.832 [0.805, 0.859] | 0.642 [0.627, 0.658] | 0.445 [0.432, 0.459] | 0.580 [0.563, 0.597] |
| six-head CNN, SGD, UPGrad | 0.682 [0.670, 0.695] | 0.668 [0.641, 0.691] | 0.687 [0.674, 0.702] | 0.424 [0.410, 0.440] | 0.519 [0.502, 0.536] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 91 | 192 | 550 |
| six-head CNN, SGD, MGDA | 124 | 132 | 205 | 537 |
| six-head CNN, SGD, MGDA-GN | 193 | 63 | 276 | 466 |
| six-head CNN, SGD, MGDA-LN | 190 | 66 | 249 | 493 |
| six-head CNN, SGD, MGDA-LGN | 181 | 75 | 264 | 478 |
| six-head CNN, SGD, SVD-PGA | 208 | 48 | 287 | 455 |
| six-head CNN, SGD, OSNMF-PGA | 213 | 43 | 266 | 476 |
| six-head CNN, SGD, UPGrad | 171 | 85 | 232 | 510 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.687 [0.678, 0.695] | 0.659 [0.648, 0.669] | 0.737 [0.723, 0.751] | 0.816 [0.806, 0.824] | 0.729 [0.721, 0.737] |
| six-head CNN, SGD, MGDA | 0.670 [0.655, 0.684] | 0.633 [0.614, 0.650] | 0.737 [0.715, 0.759] | 0.809 [0.796, 0.823] | 0.710 [0.695, 0.724] |
| six-head CNN, SGD, MGDA-GN | 0.670 [0.658, 0.682] | 0.630 [0.614, 0.645] | 0.742 [0.723, 0.759] | 0.812 [0.801, 0.823] | 0.709 [0.696, 0.721] |
| six-head CNN, SGD, MGDA-LN | 0.689 [0.675, 0.703] | 0.656 [0.639, 0.673] | 0.748 [0.729, 0.767] | 0.821 [0.810, 0.834] | 0.729 [0.716, 0.743] |
| six-head CNN, SGD, MGDA-LGN | 0.676 [0.664, 0.688] | 0.637 [0.622, 0.653] | 0.745 [0.729, 0.762] | 0.815 [0.804, 0.826] | 0.715 [0.703, 0.727] |
| six-head CNN, SGD, SVD-PGA | 0.667 [0.654, 0.680] | 0.622 [0.604, 0.637] | 0.748 [0.729, 0.767] | 0.813 [0.801, 0.826] | 0.705 [0.692, 0.717] |
| six-head CNN, SGD, OSNMF-PGA | 0.676 [0.664, 0.687] | 0.641 [0.626, 0.655] | 0.740 [0.723, 0.759] | 0.813 [0.801, 0.824] | 0.716 [0.705, 0.728] |
| six-head CNN, SGD, UPGrad | 0.660 [0.648, 0.672] | 0.598 [0.582, 0.614] | 0.770 [0.751, 0.789] | 0.821 [0.808, 0.833] | 0.692 [0.679, 0.704] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 420 | 217 | 95 | 266 |
| six-head CNN, SGD, MGDA | 403 | 234 | 95 | 266 |
| six-head CNN, SGD, MGDA-GN | 401 | 236 | 93 | 268 |
| six-head CNN, SGD, MGDA-LN | 418 | 219 | 91 | 270 |
| six-head CNN, SGD, MGDA-LGN | 406 | 231 | 92 | 269 |
| six-head CNN, SGD, SVD-PGA | 396 | 241 | 91 | 270 |
| six-head CNN, SGD, OSNMF-PGA | 408 | 229 | 94 | 267 |
| six-head CNN, SGD, UPGrad | 381 | 256 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.596 [0.586, 0.607] | 0.455 [0.439, 0.470] | 0.756 [0.739, 0.770] | 0.677 [0.662, 0.693] | 0.544 [0.530, 0.558] |
| six-head CNN, SGD, MGDA | 0.586 [0.568, 0.604] | 0.437 [0.409, 0.465] | 0.753 [0.730, 0.776] | 0.665 [0.641, 0.691] | 0.527 [0.502, 0.552] |
| six-head CNN, SGD, MGDA-GN | 0.579 [0.564, 0.595] | 0.417 [0.394, 0.439] | 0.761 [0.744, 0.781] | 0.663 [0.641, 0.685] | 0.512 [0.489, 0.534] |
| six-head CNN, SGD, MGDA-LN | 0.611 [0.595, 0.627] | 0.480 [0.455, 0.505] | 0.759 [0.739, 0.778] | 0.691 [0.669, 0.712] | 0.566 [0.543, 0.589] |
| six-head CNN, SGD, MGDA-LGN | 0.599 [0.587, 0.611] | 0.455 [0.437, 0.472] | 0.761 [0.741, 0.778] | 0.682 [0.663, 0.700] | 0.545 [0.530, 0.563] |
| six-head CNN, SGD, SVD-PGA | 0.580 [0.564, 0.596] | 0.414 [0.391, 0.439] | 0.767 [0.747, 0.787] | 0.667 [0.643, 0.690] | 0.511 [0.489, 0.534] |
| six-head CNN, SGD, OSNMF-PGA | 0.590 [0.576, 0.604] | 0.439 [0.419, 0.460] | 0.759 [0.739, 0.778] | 0.672 [0.652, 0.692] | 0.531 [0.512, 0.551] |
| six-head CNN, SGD, UPGrad | 0.568 [0.553, 0.583] | 0.374 [0.354, 0.394] | 0.787 [0.767, 0.807] | 0.664 [0.640, 0.688] | 0.478 [0.458, 0.499] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 180 | 216 | 86 | 266 |
| six-head CNN, SGD, MGDA | 173 | 223 | 87 | 265 |
| six-head CNN, SGD, MGDA-GN | 165 | 231 | 84 | 268 |
| six-head CNN, SGD, MGDA-LN | 190 | 206 | 85 | 267 |
| six-head CNN, SGD, MGDA-LGN | 180 | 216 | 84 | 268 |
| six-head CNN, SGD, SVD-PGA | 164 | 232 | 82 | 270 |
| six-head CNN, SGD, OSNMF-PGA | 174 | 222 | 85 | 267 |
| six-head CNN, SGD, UPGrad | 148 | 248 | 75 | 277 |
