# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.900 [0.888, 0.912] |
| six-head CNN, SGD, MGDA | 0.872 [0.857, 0.887] |
| six-head CNN, SGD, MGDA-GN | 0.898 [0.883, 0.912] |
| six-head CNN, SGD, MGDA-LN | 0.882 [0.866, 0.897] |
| six-head CNN, SGD, MGDA-LGN | 0.883 [0.867, 0.897] |
| six-head CNN, SGD, SVD-PGA | 0.888 [0.872, 0.903] |
| six-head CNN, SGD, OSNMF-PGA | 0.893 [0.878, 0.907] |
| six-head CNN, SGD, UPGrad | 0.888 [0.875, 0.901] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.988 | 0.965 |
| six-head CNN, SGD, LS | Cab Franc | 0.832 | 0.835 |
| six-head CNN, SGD, LS | Chardonnay | 0.984 | 0.976 |
| six-head CNN, SGD, LS | Vidal | 0.796 | 0.819 |
| six-head CNN, SGD, MGDA | Baco | 1.000 | 0.969 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.736 | 0.814 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.917 |
| six-head CNN, SGD, MGDA | Vidal | 0.780 | 0.777 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.992 | 0.976 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.820 | 0.844 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.960 | 0.972 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.820 | 0.801 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.992 | 0.976 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.868 | 0.792 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.964 | 0.945 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.704 | 0.811 |
| six-head CNN, SGD, MGDA-LGN | Baco | 1.000 | 0.969 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.772 | 0.832 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.968 | 0.934 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.792 | 0.789 |
| six-head CNN, SGD, SVD-PGA | Baco | 1.000 | 0.976 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.788 | 0.835 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.960 | 0.934 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.804 | 0.801 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.992 | 0.976 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.768 | 0.865 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.960 | 0.960 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.852 | 0.777 |
| six-head CNN, SGD, UPGrad | Baco | 0.952 | 0.987 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.852 | 0.804 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.968 | 0.945 |
| six-head CNN, SGD, UPGrad | Vidal | 0.780 | 0.819 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 245 | 0 | 0 | 3 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 208 | 4 | 38 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 246 | 3 |
| six-head CNN, SGD, LS | Vidal | 9 | 40 | 2 | 199 |
| six-head CNN, SGD, MGDA | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 184 | 16 | 50 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 1 | 243 | 6 |
| six-head CNN, SGD, MGDA | Vidal | 8 | 41 | 6 | 195 |
| six-head CNN, SGD, MGDA-GN | Baco | 246 | 0 | 2 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 205 | 4 | 41 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, SGD, MGDA-GN | Vidal | 6 | 38 | 1 | 205 |
| six-head CNN, SGD, MGDA-LN | Baco | 246 | 0 | 1 | 1 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 217 | 2 | 31 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, MGDA-LN | Vidal | 6 | 57 | 11 | 176 |
| six-head CNN, SGD, MGDA-LGN | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 193 | 11 | 46 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 8 | 38 | 6 | 198 |
| six-head CNN, SGD, SVD-PGA | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 197 | 13 | 40 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, SGD, SVD-PGA | Vidal | 6 | 39 | 4 | 201 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 246 | 0 | 2 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 192 | 7 | 51 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 6 | 30 | 1 | 213 |
| six-head CNN, SGD, UPGrad | Baco | 236 | 0 | 9 | 3 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 213 | 5 | 32 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, UPGrad | Vidal | 3 | 52 | 0 | 195 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.603 [0.588, 0.618] | 0.682 [0.655, 0.706] | 0.562 [0.544, 0.578] | 0.446 [0.433, 0.459] | 0.540 [0.523, 0.556] |
| six-head CNN, SGD, MGDA | 0.553 [0.536, 0.571] | 0.627 [0.592, 0.663] | 0.515 [0.497, 0.535] | 0.401 [0.384, 0.417] | 0.489 [0.467, 0.510] |
| six-head CNN, SGD, MGDA-GN | 0.563 [0.547, 0.579] | 0.820 [0.784, 0.855] | 0.430 [0.414, 0.448] | 0.427 [0.414, 0.439] | 0.561 [0.542, 0.578] |
| six-head CNN, SGD, MGDA-LN | 0.590 [0.571, 0.607] | 0.741 [0.710, 0.773] | 0.511 [0.489, 0.533] | 0.440 [0.423, 0.455] | 0.552 [0.532, 0.572] |
| six-head CNN, SGD, MGDA-LGN | 0.556 [0.543, 0.570] | 0.859 [0.827, 0.886] | 0.400 [0.387, 0.414] | 0.425 [0.415, 0.435] | 0.569 [0.553, 0.583] |
| six-head CNN, SGD, SVD-PGA | 0.580 [0.564, 0.596] | 0.718 [0.686, 0.749] | 0.509 [0.489, 0.529] | 0.431 [0.416, 0.445] | 0.538 [0.520, 0.556] |
| six-head CNN, SGD, OSNMF-PGA | 0.547 [0.529, 0.563] | 0.706 [0.675, 0.737] | 0.465 [0.446, 0.483] | 0.405 [0.392, 0.418] | 0.515 [0.497, 0.532] |
| six-head CNN, SGD, UPGrad | 0.596 [0.576, 0.615] | 0.718 [0.682, 0.753] | 0.533 [0.511, 0.558] | 0.443 [0.426, 0.460] | 0.548 [0.526, 0.569] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 81 | 216 | 277 |
| six-head CNN, SGD, MGDA | 160 | 95 | 239 | 254 |
| six-head CNN, SGD, MGDA-GN | 209 | 46 | 281 | 212 |
| six-head CNN, SGD, MGDA-LN | 189 | 66 | 241 | 252 |
| six-head CNN, SGD, MGDA-LGN | 219 | 36 | 296 | 197 |
| six-head CNN, SGD, SVD-PGA | 183 | 72 | 242 | 251 |
| six-head CNN, SGD, OSNMF-PGA | 180 | 75 | 264 | 229 |
| six-head CNN, SGD, UPGrad | 183 | 72 | 230 | 263 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.694 [0.682, 0.706] | 0.680 [0.652, 0.703] | 0.699 [0.686, 0.713] | 0.438 [0.423, 0.453] | 0.533 [0.515, 0.550] |
| six-head CNN, SGD, MGDA | 0.629 [0.614, 0.643] | 0.625 [0.594, 0.660] | 0.631 [0.615, 0.646] | 0.369 [0.352, 0.385] | 0.464 [0.443, 0.485] |
| six-head CNN, SGD, MGDA-GN | 0.628 [0.614, 0.642] | 0.816 [0.781, 0.852] | 0.563 [0.549, 0.577] | 0.392 [0.379, 0.405] | 0.530 [0.511, 0.547] |
| six-head CNN, SGD, MGDA-LN | 0.673 [0.657, 0.688] | 0.738 [0.707, 0.770] | 0.651 [0.632, 0.668] | 0.422 [0.405, 0.439] | 0.537 [0.516, 0.557] |
| six-head CNN, SGD, MGDA-LGN | 0.634 [0.620, 0.648] | 0.855 [0.824, 0.883] | 0.558 [0.542, 0.574] | 0.400 [0.388, 0.412] | 0.545 [0.529, 0.561] |
| six-head CNN, SGD, SVD-PGA | 0.671 [0.657, 0.684] | 0.715 [0.684, 0.742] | 0.656 [0.640, 0.673] | 0.418 [0.402, 0.432] | 0.527 [0.509, 0.545] |
| six-head CNN, SGD, OSNMF-PGA | 0.617 [0.604, 0.631] | 0.703 [0.672, 0.734] | 0.588 [0.574, 0.601] | 0.370 [0.357, 0.384] | 0.485 [0.466, 0.503] |
| six-head CNN, SGD, UPGrad | 0.690 [0.674, 0.706] | 0.715 [0.680, 0.750] | 0.682 [0.664, 0.699] | 0.437 [0.418, 0.455] | 0.542 [0.519, 0.564] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 82 | 223 | 519 |
| six-head CNN, SGD, MGDA | 160 | 96 | 274 | 468 |
| six-head CNN, SGD, MGDA-GN | 209 | 47 | 324 | 418 |
| six-head CNN, SGD, MGDA-LN | 189 | 67 | 259 | 483 |
| six-head CNN, SGD, MGDA-LGN | 219 | 37 | 328 | 414 |
| six-head CNN, SGD, SVD-PGA | 183 | 73 | 255 | 487 |
| six-head CNN, SGD, OSNMF-PGA | 180 | 76 | 306 | 436 |
| six-head CNN, SGD, UPGrad | 183 | 73 | 236 | 506 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.689 [0.676, 0.702] | 0.642 [0.625, 0.658] | 0.773 [0.748, 0.798] | 0.833 [0.818, 0.849] | 0.725 [0.712, 0.738] |
| six-head CNN, SGD, MGDA | 0.651 [0.636, 0.666] | 0.570 [0.549, 0.590] | 0.795 [0.773, 0.817] | 0.831 [0.814, 0.848] | 0.676 [0.660, 0.692] |
| six-head CNN, SGD, MGDA-GN | 0.651 [0.639, 0.662] | 0.579 [0.564, 0.595] | 0.778 [0.762, 0.792] | 0.822 [0.811, 0.833] | 0.680 [0.667, 0.692] |
| six-head CNN, SGD, MGDA-LN | 0.675 [0.661, 0.688] | 0.642 [0.623, 0.659] | 0.734 [0.712, 0.756] | 0.810 [0.797, 0.824] | 0.716 [0.702, 0.730] |
| six-head CNN, SGD, MGDA-LGN | 0.681 [0.670, 0.691] | 0.641 [0.626, 0.655] | 0.753 [0.737, 0.770] | 0.821 [0.810, 0.830] | 0.720 [0.708, 0.730] |
| six-head CNN, SGD, SVD-PGA | 0.678 [0.667, 0.688] | 0.639 [0.625, 0.653] | 0.748 [0.731, 0.762] | 0.817 [0.808, 0.826] | 0.717 [0.706, 0.727] |
| six-head CNN, SGD, OSNMF-PGA | 0.649 [0.638, 0.660] | 0.568 [0.554, 0.582] | 0.792 [0.778, 0.806] | 0.828 [0.818, 0.839] | 0.674 [0.662, 0.686] |
| six-head CNN, SGD, UPGrad | 0.676 [0.663, 0.689] | 0.620 [0.603, 0.637] | 0.776 [0.753, 0.798] | 0.830 [0.816, 0.844] | 0.710 [0.696, 0.723] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 409 | 228 | 82 | 279 |
| six-head CNN, SGD, MGDA | 363 | 274 | 74 | 287 |
| six-head CNN, SGD, MGDA-GN | 369 | 268 | 80 | 281 |
| six-head CNN, SGD, MGDA-LN | 409 | 228 | 96 | 265 |
| six-head CNN, SGD, MGDA-LGN | 408 | 229 | 89 | 272 |
| six-head CNN, SGD, SVD-PGA | 407 | 230 | 91 | 270 |
| six-head CNN, SGD, OSNMF-PGA | 362 | 275 | 75 | 286 |
| six-head CNN, SGD, UPGrad | 395 | 242 | 81 | 280 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.598 [0.580, 0.615] | 0.424 [0.399, 0.449] | 0.793 [0.770, 0.815] | 0.697 [0.669, 0.725] | 0.527 [0.503, 0.552] |
| six-head CNN, SGD, MGDA | 0.561 [0.543, 0.579] | 0.341 [0.313, 0.369] | 0.810 [0.787, 0.832] | 0.668 [0.635, 0.701] | 0.452 [0.421, 0.479] |
| six-head CNN, SGD, MGDA-GN | 0.566 [0.553, 0.579] | 0.361 [0.341, 0.381] | 0.795 [0.781, 0.810] | 0.665 [0.645, 0.685] | 0.468 [0.449, 0.489] |
| six-head CNN, SGD, MGDA-LN | 0.588 [0.571, 0.606] | 0.444 [0.417, 0.470] | 0.750 [0.727, 0.773] | 0.667 [0.644, 0.691] | 0.533 [0.508, 0.557] |
| six-head CNN, SGD, MGDA-LGN | 0.588 [0.575, 0.603] | 0.424 [0.402, 0.447] | 0.773 [0.758, 0.790] | 0.677 [0.658, 0.697] | 0.522 [0.501, 0.544] |
| six-head CNN, SGD, SVD-PGA | 0.588 [0.575, 0.602] | 0.432 [0.414, 0.452] | 0.764 [0.750, 0.778] | 0.673 [0.656, 0.691] | 0.526 [0.508, 0.545] |
| six-head CNN, SGD, OSNMF-PGA | 0.566 [0.553, 0.576] | 0.348 [0.333, 0.364] | 0.810 [0.795, 0.824] | 0.673 [0.652, 0.693] | 0.459 [0.442, 0.475] |
| six-head CNN, SGD, UPGrad | 0.591 [0.575, 0.607] | 0.412 [0.386, 0.437] | 0.793 [0.773, 0.813] | 0.691 [0.667, 0.717] | 0.516 [0.493, 0.539] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 168 | 228 | 73 | 279 |
| six-head CNN, SGD, MGDA | 135 | 261 | 67 | 285 |
| six-head CNN, SGD, MGDA-GN | 143 | 253 | 72 | 280 |
| six-head CNN, SGD, MGDA-LN | 176 | 220 | 88 | 264 |
| six-head CNN, SGD, MGDA-LGN | 168 | 228 | 80 | 272 |
| six-head CNN, SGD, SVD-PGA | 171 | 225 | 83 | 269 |
| six-head CNN, SGD, OSNMF-PGA | 138 | 258 | 67 | 285 |
| six-head CNN, SGD, UPGrad | 163 | 233 | 73 | 279 |
