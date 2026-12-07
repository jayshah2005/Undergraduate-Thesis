# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.902 [0.888, 0.916] |
| six-head small ResNet, SGD, MGDA | 0.862 [0.846, 0.877] |
| six-head small ResNet, SGD, MGDA-LN | 0.851 [0.837, 0.866] |
| six-head small ResNet, SGD, MGDA-LGN | 0.884 [0.872, 0.896] |
| six-head small ResNet, SGD, SVD-PGA | 0.873 [0.860, 0.887] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.896 [0.883, 0.909] |
| six-head small ResNet, SGD, UPGrad | 0.878 [0.863, 0.891] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.964 | 0.937 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.892 | 0.861 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.960 | 0.980 |
| six-head small ResNet, SGD, LS | Vidal | 0.792 | 0.828 |
| six-head small ResNet, SGD, MGDA | Baco | 0.980 | 0.980 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.760 | 0.757 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.968 | 0.984 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.740 | 0.731 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.923 | 0.923 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.800 | 0.873 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.896 | 0.953 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.784 | 0.685 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.996 | 0.939 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.792 | 0.850 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.956 | 0.948 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.792 | 0.792 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.927 | 0.970 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.808 | 0.815 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.964 | 0.964 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.792 | 0.753 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.964 | 0.976 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.872 | 0.813 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.960 | 0.984 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.817 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.952 | 0.987 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.772 | 0.814 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.968 | 0.968 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.820 | 0.754 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 239 | 0 | 0 | 9 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 223 | 3 | 24 |
| six-head small ResNet, SGD, LS | Chardonnay | 1 | 1 | 240 | 8 |
| six-head small ResNet, SGD, LS | Vidal | 15 | 35 | 2 | 198 |
| six-head small ResNet, SGD, MGDA | Baco | 243 | 0 | 0 | 5 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 190 | 2 | 58 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 3 | 242 | 5 |
| six-head small ResNet, SGD, MGDA | Vidal | 5 | 58 | 2 | 185 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 229 | 0 | 3 | 16 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 200 | 2 | 48 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 0 | 224 | 26 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 19 | 29 | 6 | 196 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 247 | 0 | 0 | 1 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 198 | 12 | 40 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 239 | 11 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 16 | 35 | 1 | 198 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 230 | 1 | 1 | 16 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 202 | 8 | 40 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 7 | 45 | 0 | 198 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 239 | 0 | 1 | 8 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 218 | 3 | 29 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 1 | 2 | 240 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 5 | 48 | 0 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 236 | 0 | 2 | 10 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 193 | 5 | 52 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 3 | 0 | 242 | 5 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 44 | 1 | 205 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.591 [0.575, 0.607] | 0.733 [0.706, 0.761] | 0.517 [0.499, 0.535] | 0.440 [0.427, 0.453] | 0.550 [0.533, 0.566] |
| six-head small ResNet, SGD, MGDA | 0.622 [0.603, 0.640] | 0.608 [0.576, 0.635] | 0.629 [0.604, 0.653] | 0.459 [0.439, 0.479] | 0.523 [0.500, 0.544] |
| six-head small ResNet, SGD, MGDA-LN | 0.612 [0.600, 0.624] | 0.678 [0.663, 0.694] | 0.578 [0.562, 0.594] | 0.454 [0.443, 0.466] | 0.544 [0.532, 0.556] |
| six-head small ResNet, SGD, MGDA-LGN | 0.603 [0.586, 0.620] | 0.725 [0.694, 0.757] | 0.540 [0.519, 0.560] | 0.449 [0.433, 0.465] | 0.555 [0.535, 0.574] |
| six-head small ResNet, SGD, SVD-PGA | 0.567 [0.551, 0.583] | 0.753 [0.725, 0.780] | 0.471 [0.452, 0.489] | 0.424 [0.411, 0.437] | 0.542 [0.525, 0.559] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.618 [0.598, 0.639] | 0.788 [0.753, 0.824] | 0.529 [0.505, 0.554] | 0.464 [0.447, 0.482] | 0.584 [0.563, 0.606] |
| six-head small ResNet, SGD, UPGrad | 0.575 [0.559, 0.591] | 0.745 [0.710, 0.780] | 0.487 [0.469, 0.503] | 0.429 [0.415, 0.443] | 0.544 [0.525, 0.563] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 187 | 68 | 238 | 255 |
| six-head small ResNet, SGD, MGDA | 155 | 100 | 183 | 310 |
| six-head small ResNet, SGD, MGDA-LN | 173 | 82 | 208 | 285 |
| six-head small ResNet, SGD, MGDA-LGN | 185 | 70 | 227 | 266 |
| six-head small ResNet, SGD, SVD-PGA | 192 | 63 | 261 | 232 |
| six-head small ResNet, SGD, OSNMF-PGA | 201 | 54 | 232 | 261 |
| six-head small ResNet, SGD, UPGrad | 190 | 65 | 253 | 240 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.689 [0.677, 0.701] | 0.730 [0.703, 0.762] | 0.675 [0.662, 0.689] | 0.437 [0.424, 0.451] | 0.547 [0.530, 0.565] |
| six-head small ResNet, SGD, MGDA | 0.700 [0.683, 0.716] | 0.605 [0.574, 0.637] | 0.733 [0.713, 0.752] | 0.439 [0.417, 0.461] | 0.509 [0.486, 0.531] |
| six-head small ResNet, SGD, MGDA-LN | 0.670 [0.656, 0.683] | 0.676 [0.660, 0.691] | 0.668 [0.651, 0.686] | 0.413 [0.400, 0.427] | 0.513 [0.499, 0.526] |
| six-head small ResNet, SGD, MGDA-LGN | 0.640 [0.623, 0.656] | 0.723 [0.691, 0.758] | 0.612 [0.592, 0.631] | 0.391 [0.376, 0.407] | 0.508 [0.488, 0.527] |
| six-head small ResNet, SGD, SVD-PGA | 0.662 [0.649, 0.677] | 0.750 [0.719, 0.777] | 0.632 [0.617, 0.647] | 0.413 [0.399, 0.428] | 0.533 [0.515, 0.551] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.701 [0.685, 0.717] | 0.785 [0.750, 0.824] | 0.673 [0.655, 0.690] | 0.453 [0.436, 0.471] | 0.574 [0.552, 0.597] |
| six-head small ResNet, SGD, UPGrad | 0.633 [0.620, 0.645] | 0.742 [0.707, 0.773] | 0.596 [0.582, 0.608] | 0.388 [0.374, 0.400] | 0.509 [0.490, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 187 | 69 | 241 | 501 |
| six-head small ResNet, SGD, MGDA | 155 | 101 | 198 | 544 |
| six-head small ResNet, SGD, MGDA-LN | 173 | 83 | 246 | 496 |
| six-head small ResNet, SGD, MGDA-LGN | 185 | 71 | 288 | 454 |
| six-head small ResNet, SGD, SVD-PGA | 192 | 64 | 273 | 469 |
| six-head small ResNet, SGD, OSNMF-PGA | 201 | 55 | 243 | 499 |
| six-head small ResNet, SGD, UPGrad | 190 | 66 | 300 | 442 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.654 [0.640, 0.668] | 0.592 [0.575, 0.609] | 0.765 [0.740, 0.789] | 0.816 [0.799, 0.834] | 0.686 [0.672, 0.700] |
| six-head small ResNet, SGD, MGDA | 0.659 [0.643, 0.675] | 0.684 [0.666, 0.703] | 0.615 [0.590, 0.640] | 0.758 [0.745, 0.771] | 0.719 [0.705, 0.733] |
| six-head small ResNet, SGD, MGDA-LN | 0.674 [0.661, 0.687] | 0.611 [0.593, 0.628] | 0.787 [0.770, 0.803] | 0.835 [0.824, 0.846] | 0.705 [0.692, 0.719] |
| six-head small ResNet, SGD, MGDA-LGN | 0.664 [0.651, 0.676] | 0.617 [0.601, 0.631] | 0.748 [0.723, 0.773] | 0.812 [0.798, 0.827] | 0.701 [0.689, 0.713] |
| six-head small ResNet, SGD, SVD-PGA | 0.687 [0.676, 0.698] | 0.684 [0.672, 0.697] | 0.693 [0.670, 0.715] | 0.797 [0.785, 0.809] | 0.736 [0.727, 0.746] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.685 [0.676, 0.694] | 0.680 [0.669, 0.691] | 0.695 [0.681, 0.709] | 0.797 [0.789, 0.806] | 0.734 [0.725, 0.742] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.655, 0.682] | 0.634 [0.619, 0.650] | 0.729 [0.706, 0.753] | 0.805 [0.791, 0.819] | 0.709 [0.697, 0.722] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 377 | 260 | 85 | 276 |
| six-head small ResNet, SGD, MGDA | 436 | 201 | 139 | 222 |
| six-head small ResNet, SGD, MGDA-LN | 389 | 248 | 77 | 284 |
| six-head small ResNet, SGD, MGDA-LGN | 393 | 244 | 91 | 270 |
| six-head small ResNet, SGD, SVD-PGA | 436 | 201 | 111 | 250 |
| six-head small ResNet, SGD, OSNMF-PGA | 433 | 204 | 110 | 251 |
| six-head small ResNet, SGD, UPGrad | 404 | 233 | 98 | 263 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.557 [0.540, 0.576] | 0.356 [0.331, 0.381] | 0.784 [0.759, 0.810] | 0.650 [0.618, 0.682] | 0.460 [0.435, 0.486] |
| six-head small ResNet, SGD, MGDA | 0.560 [0.541, 0.580] | 0.497 [0.470, 0.525] | 0.631 [0.602, 0.659] | 0.602 [0.580, 0.625] | 0.545 [0.521, 0.569] |
| six-head small ResNet, SGD, MGDA-LN | 0.588 [0.574, 0.604] | 0.396 [0.374, 0.422] | 0.804 [0.784, 0.824] | 0.695 [0.672, 0.719] | 0.505 [0.483, 0.528] |
| six-head small ResNet, SGD, MGDA-LGN | 0.567 [0.551, 0.583] | 0.391 [0.369, 0.412] | 0.764 [0.739, 0.787] | 0.651 [0.625, 0.677] | 0.489 [0.466, 0.510] |
| six-head small ResNet, SGD, SVD-PGA | 0.595 [0.580, 0.610] | 0.492 [0.472, 0.513] | 0.710 [0.688, 0.733] | 0.657 [0.636, 0.676] | 0.563 [0.545, 0.580] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.592 [0.582, 0.604] | 0.487 [0.470, 0.505] | 0.710 [0.696, 0.724] | 0.654 [0.641, 0.668] | 0.559 [0.543, 0.574] |
| six-head small ResNet, SGD, UPGrad | 0.571 [0.553, 0.588] | 0.414 [0.389, 0.439] | 0.747 [0.722, 0.770] | 0.648 [0.622, 0.673] | 0.505 [0.481, 0.528] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 141 | 255 | 76 | 276 |
| six-head small ResNet, SGD, MGDA | 197 | 199 | 130 | 222 |
| six-head small ResNet, SGD, MGDA-LN | 157 | 239 | 69 | 283 |
| six-head small ResNet, SGD, MGDA-LGN | 155 | 241 | 83 | 269 |
| six-head small ResNet, SGD, SVD-PGA | 195 | 201 | 102 | 250 |
| six-head small ResNet, SGD, OSNMF-PGA | 193 | 203 | 102 | 250 |
| six-head small ResNet, SGD, UPGrad | 164 | 232 | 89 | 263 |
