# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.897 [0.883, 0.911] |
| six-head CNN, SGD, MGDA | 0.867 [0.853, 0.881] |
| six-head CNN, SGD, MGDA-GN | 0.885 [0.869, 0.900] |
| six-head CNN, SGD, MGDA-LN | 0.875 [0.857, 0.891] |
| six-head CNN, SGD, MGDA-LGN | 0.873 [0.857, 0.888] |
| six-head CNN, SGD, SVD-PGA | 0.880 [0.864, 0.896] |
| six-head CNN, SGD, OSNMF-PGA | 0.862 [0.845, 0.877] |
| six-head CNN, SGD, UPGrad | 0.892 [0.879, 0.905] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.952 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.852 | 0.835 |
| six-head CNN, SGD, LS | Chardonnay | 0.952 | 0.960 |
| six-head CNN, SGD, LS | Vidal | 0.832 | 0.803 |
| six-head CNN, SGD, MGDA | Baco | 0.988 | 0.968 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.708 | 0.812 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.957 |
| six-head CNN, SGD, MGDA | Vidal | 0.800 | 0.733 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.992 | 0.976 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.780 | 0.819 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.968 | 0.945 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.800 | 0.794 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.964 | 0.976 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.860 | 0.799 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.960 | 0.913 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.716 | 0.810 |
| six-head CNN, SGD, MGDA-LGN | Baco | 1.000 | 0.969 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.756 | 0.797 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.968 | 0.972 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.768 | 0.750 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.931 | 0.975 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.780 | 0.852 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.972 | 0.880 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.836 | 0.816 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.899 | 0.974 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.768 | 0.850 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.964 | 0.861 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.816 | 0.776 |
| six-head CNN, SGD, UPGrad | Baco | 0.980 | 0.988 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.840 | 0.814 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.964 | 0.949 |
| six-head CNN, SGD, UPGrad | Vidal | 0.784 | 0.817 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 236 | 0 | 6 | 6 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 213 | 4 | 33 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 238 | 12 |
| six-head CNN, SGD, LS | Vidal | 0 | 42 | 0 | 208 |
| six-head CNN, SGD, MGDA | Baco | 245 | 0 | 3 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 177 | 7 | 66 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 8 | 41 | 1 | 200 |
| six-head CNN, SGD, MGDA-GN | Baco | 246 | 0 | 2 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 195 | 11 | 44 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA-GN | Vidal | 6 | 43 | 1 | 200 |
| six-head CNN, SGD, MGDA-LN | Baco | 239 | 0 | 9 | 0 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 215 | 2 | 33 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 1 | 240 | 9 |
| six-head CNN, SGD, MGDA-LN | Vidal | 6 | 53 | 12 | 179 |
| six-head CNN, SGD, MGDA-LGN | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 189 | 5 | 56 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 8 | 48 | 2 | 192 |
| six-head CNN, SGD, SVD-PGA | Baco | 231 | 0 | 16 | 1 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 195 | 16 | 39 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, SVD-PGA | Vidal | 6 | 34 | 1 | 209 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 223 | 0 | 23 | 2 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 192 | 10 | 48 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 6 | 34 | 6 | 204 |
| six-head CNN, SGD, UPGrad | Baco | 243 | 0 | 5 | 0 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 210 | 5 | 35 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, UPGrad | Vidal | 3 | 48 | 3 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.636 [0.618, 0.655] | 0.698 [0.667, 0.725] | 0.604 [0.580, 0.629] | 0.477 [0.458, 0.496] | 0.567 [0.546, 0.587] |
| six-head CNN, SGD, MGDA | 0.543 [0.524, 0.560] | 0.686 [0.647, 0.722] | 0.469 [0.448, 0.489] | 0.400 [0.384, 0.416] | 0.506 [0.483, 0.526] |
| six-head CNN, SGD, MGDA-GN | 0.579 [0.560, 0.596] | 0.812 [0.776, 0.847] | 0.458 [0.438, 0.479] | 0.437 [0.422, 0.450] | 0.568 [0.549, 0.586] |
| six-head CNN, SGD, MGDA-LN | 0.616 [0.596, 0.636] | 0.710 [0.671, 0.749] | 0.568 [0.546, 0.592] | 0.459 [0.441, 0.479] | 0.558 [0.534, 0.582] |
| six-head CNN, SGD, MGDA-LGN | 0.560 [0.544, 0.576] | 0.835 [0.804, 0.867] | 0.418 [0.400, 0.436] | 0.426 [0.413, 0.438] | 0.564 [0.546, 0.581] |
| six-head CNN, SGD, SVD-PGA | 0.560 [0.541, 0.578] | 0.804 [0.765, 0.839] | 0.434 [0.416, 0.454] | 0.424 [0.409, 0.437] | 0.555 [0.534, 0.574] |
| six-head CNN, SGD, OSNMF-PGA | 0.553 [0.536, 0.570] | 0.710 [0.678, 0.741] | 0.473 [0.454, 0.493] | 0.410 [0.396, 0.424] | 0.520 [0.501, 0.538] |
| six-head CNN, SGD, UPGrad | 0.598 [0.586, 0.610] | 0.690 [0.671, 0.706] | 0.550 [0.533, 0.566] | 0.442 [0.432, 0.453] | 0.539 [0.527, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 77 | 195 | 298 |
| six-head CNN, SGD, MGDA | 175 | 80 | 262 | 231 |
| six-head CNN, SGD, MGDA-GN | 207 | 48 | 267 | 226 |
| six-head CNN, SGD, MGDA-LN | 181 | 74 | 213 | 280 |
| six-head CNN, SGD, MGDA-LGN | 213 | 42 | 287 | 206 |
| six-head CNN, SGD, SVD-PGA | 205 | 50 | 279 | 214 |
| six-head CNN, SGD, OSNMF-PGA | 181 | 74 | 260 | 233 |
| six-head CNN, SGD, UPGrad | 176 | 79 | 222 | 271 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.687 [0.671, 0.702] | 0.695 [0.664, 0.723] | 0.685 [0.667, 0.702] | 0.432 [0.415, 0.449] | 0.533 [0.513, 0.552] |
| six-head CNN, SGD, MGDA | 0.620 [0.604, 0.635] | 0.684 [0.648, 0.723] | 0.598 [0.582, 0.615] | 0.370 [0.354, 0.386] | 0.480 [0.459, 0.501] |
| six-head CNN, SGD, MGDA-GN | 0.676 [0.662, 0.691] | 0.809 [0.773, 0.844] | 0.631 [0.615, 0.646] | 0.430 [0.416, 0.445] | 0.562 [0.542, 0.581] |
| six-head CNN, SGD, MGDA-LN | 0.690 [0.673, 0.707] | 0.707 [0.668, 0.746] | 0.685 [0.666, 0.702] | 0.436 [0.417, 0.456] | 0.539 [0.516, 0.565] |
| six-head CNN, SGD, MGDA-LGN | 0.632 [0.616, 0.648] | 0.832 [0.797, 0.863] | 0.563 [0.544, 0.582] | 0.397 [0.382, 0.411] | 0.537 [0.519, 0.555] |
| six-head CNN, SGD, SVD-PGA | 0.624 [0.609, 0.638] | 0.801 [0.762, 0.836] | 0.563 [0.550, 0.577] | 0.388 [0.374, 0.401] | 0.522 [0.502, 0.541] |
| six-head CNN, SGD, OSNMF-PGA | 0.619 [0.606, 0.633] | 0.707 [0.676, 0.738] | 0.589 [0.574, 0.602] | 0.372 [0.359, 0.386] | 0.488 [0.470, 0.505] |
| six-head CNN, SGD, UPGrad | 0.695 [0.685, 0.704] | 0.688 [0.668, 0.707] | 0.698 [0.687, 0.709] | 0.440 [0.429, 0.451] | 0.537 [0.524, 0.549] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 78 | 234 | 508 |
| six-head CNN, SGD, MGDA | 175 | 81 | 298 | 444 |
| six-head CNN, SGD, MGDA-GN | 207 | 49 | 274 | 468 |
| six-head CNN, SGD, MGDA-LN | 181 | 75 | 234 | 508 |
| six-head CNN, SGD, MGDA-LGN | 213 | 43 | 324 | 418 |
| six-head CNN, SGD, SVD-PGA | 205 | 51 | 324 | 418 |
| six-head CNN, SGD, OSNMF-PGA | 181 | 75 | 305 | 437 |
| six-head CNN, SGD, UPGrad | 176 | 80 | 224 | 518 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.661 [0.648, 0.674] | 0.601 [0.584, 0.619] | 0.767 [0.748, 0.789] | 0.820 [0.806, 0.835] | 0.694 [0.681, 0.707] |
| six-head CNN, SGD, MGDA | 0.652 [0.638, 0.666] | 0.581 [0.562, 0.598] | 0.778 [0.759, 0.798] | 0.822 [0.808, 0.837] | 0.681 [0.665, 0.696] |
| six-head CNN, SGD, MGDA-GN | 0.654 [0.643, 0.665] | 0.578 [0.562, 0.592] | 0.789 [0.778, 0.801] | 0.829 [0.819, 0.838] | 0.681 [0.669, 0.693] |
| six-head CNN, SGD, MGDA-LN | 0.670 [0.656, 0.684] | 0.620 [0.603, 0.637] | 0.759 [0.737, 0.784] | 0.820 [0.806, 0.835] | 0.706 [0.692, 0.720] |
| six-head CNN, SGD, MGDA-LGN | 0.679 [0.667, 0.690] | 0.637 [0.622, 0.651] | 0.753 [0.734, 0.773] | 0.820 [0.808, 0.832] | 0.717 [0.705, 0.728] |
| six-head CNN, SGD, SVD-PGA | 0.652 [0.639, 0.664] | 0.600 [0.582, 0.615] | 0.745 [0.726, 0.765] | 0.806 [0.793, 0.818] | 0.688 [0.674, 0.701] |
| six-head CNN, SGD, OSNMF-PGA | 0.649 [0.636, 0.663] | 0.604 [0.587, 0.623] | 0.729 [0.706, 0.751] | 0.797 [0.783, 0.811] | 0.688 [0.674, 0.701] |
| six-head CNN, SGD, UPGrad | 0.677 [0.665, 0.689] | 0.615 [0.601, 0.630] | 0.787 [0.767, 0.806] | 0.836 [0.823, 0.849] | 0.709 [0.697, 0.720] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 383 | 254 | 84 | 277 |
| six-head CNN, SGD, MGDA | 370 | 267 | 80 | 281 |
| six-head CNN, SGD, MGDA-GN | 368 | 269 | 76 | 285 |
| six-head CNN, SGD, MGDA-LN | 395 | 242 | 87 | 274 |
| six-head CNN, SGD, MGDA-LGN | 406 | 231 | 89 | 272 |
| six-head CNN, SGD, SVD-PGA | 382 | 255 | 92 | 269 |
| six-head CNN, SGD, OSNMF-PGA | 385 | 252 | 98 | 263 |
| six-head CNN, SGD, UPGrad | 392 | 245 | 77 | 284 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.564 [0.547, 0.582] | 0.366 [0.341, 0.391] | 0.787 [0.767, 0.807] | 0.659 [0.631, 0.685] | 0.471 [0.444, 0.496] |
| six-head CNN, SGD, MGDA | 0.557 [0.540, 0.574] | 0.346 [0.318, 0.371] | 0.795 [0.776, 0.815] | 0.656 [0.625, 0.684] | 0.453 [0.424, 0.479] |
| six-head CNN, SGD, MGDA-GN | 0.570 [0.559, 0.580] | 0.361 [0.343, 0.379] | 0.804 [0.790, 0.815] | 0.675 [0.657, 0.692] | 0.470 [0.453, 0.489] |
| six-head CNN, SGD, MGDA-LN | 0.583 [0.566, 0.600] | 0.412 [0.386, 0.434] | 0.776 [0.750, 0.798] | 0.674 [0.647, 0.700] | 0.511 [0.487, 0.533] |
| six-head CNN, SGD, MGDA-LGN | 0.586 [0.571, 0.600] | 0.419 [0.394, 0.442] | 0.773 [0.756, 0.790] | 0.675 [0.653, 0.697] | 0.517 [0.494, 0.539] |
| six-head CNN, SGD, SVD-PGA | 0.560 [0.544, 0.576] | 0.384 [0.361, 0.407] | 0.759 [0.739, 0.778] | 0.641 [0.618, 0.664] | 0.480 [0.457, 0.504] |
| six-head CNN, SGD, OSNMF-PGA | 0.566 [0.549, 0.582] | 0.407 [0.384, 0.432] | 0.744 [0.722, 0.767] | 0.641 [0.618, 0.665] | 0.498 [0.476, 0.521] |
| six-head CNN, SGD, UPGrad | 0.583 [0.570, 0.598] | 0.386 [0.366, 0.409] | 0.804 [0.784, 0.824] | 0.689 [0.665, 0.713] | 0.495 [0.474, 0.517] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 145 | 251 | 75 | 277 |
| six-head CNN, SGD, MGDA | 137 | 259 | 72 | 280 |
| six-head CNN, SGD, MGDA-GN | 143 | 253 | 69 | 283 |
| six-head CNN, SGD, MGDA-LN | 163 | 233 | 79 | 273 |
| six-head CNN, SGD, MGDA-LGN | 166 | 230 | 80 | 272 |
| six-head CNN, SGD, SVD-PGA | 152 | 244 | 85 | 267 |
| six-head CNN, SGD, OSNMF-PGA | 161 | 235 | 90 | 262 |
| six-head CNN, SGD, UPGrad | 153 | 243 | 69 | 283 |
