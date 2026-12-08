# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.911 [0.898, 0.924] |
| six-head small ResNet, SGD, MGDA | 0.890 [0.876, 0.903] |
| six-head small ResNet, SGD, MGDA-GN | 0.890 [0.875, 0.905] |
| six-head small ResNet, SGD, MGDA-LN | 0.886 [0.871, 0.901] |
| six-head small ResNet, SGD, MGDA-LGN | 0.875 [0.858, 0.890] |
| six-head small ResNet, SGD, SVD-PGA | 0.886 [0.870, 0.902] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.896 [0.881, 0.910] |
| six-head small ResNet, SGD, UPGrad | 0.901 [0.889, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.952 | 0.971 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.880 | 0.856 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.984 | 0.965 |
| six-head small ResNet, SGD, LS | Vidal | 0.828 | 0.852 |
| six-head small ResNet, SGD, MGDA | Baco | 1.000 | 0.965 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.816 | 0.819 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.964 | 0.964 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.780 | 0.806 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.948 | 0.963 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.832 | 0.870 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.952 | 0.941 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.828 | 0.790 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.976 | 0.913 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.800 | 0.885 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.968 | 0.984 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.800 | 0.766 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.948 | 0.944 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.824 | 0.837 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.940 | 0.955 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.788 | 0.767 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.952 | 0.971 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.812 | 0.886 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.932 | 0.955 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.848 | 0.752 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.960 | 0.967 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.828 | 0.866 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.975 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.844 | 0.784 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.968 | 0.949 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.848 | 0.872 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.992 | 0.954 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.796 | 0.822 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 236 | 0 | 6 | 6 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 220 | 2 | 28 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 2 | 246 | 2 |
| six-head small ResNet, SGD, LS | Vidal | 7 | 35 | 1 | 207 |
| six-head small ResNet, SGD, MGDA | Baco | 248 | 0 | 0 | 0 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 204 | 7 | 39 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 1 | 0 | 241 | 8 |
| six-head small ResNet, SGD, MGDA | Vidal | 8 | 45 | 2 | 195 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 235 | 0 | 6 | 7 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 208 | 4 | 38 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 9 | 29 | 5 | 207 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 242 | 0 | 1 | 5 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 200 | 1 | 49 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 23 | 25 | 2 | 200 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 235 | 0 | 7 | 6 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 206 | 3 | 41 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 2 | 235 | 13 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 14 | 38 | 1 | 197 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 236 | 0 | 0 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 203 | 3 | 44 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 3 | 233 | 14 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 7 | 23 | 8 | 212 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 238 | 0 | 1 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 207 | 4 | 39 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 30 | 1 | 211 |
| six-head small ResNet, SGD, UPGrad | Baco | 240 | 0 | 1 | 7 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 212 | 4 | 34 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 248 | 2 |
| six-head small ResNet, SGD, UPGrad | Vidal | 13 | 31 | 7 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.614 [0.600, 0.627] | 0.682 [0.659, 0.710] | 0.578 [0.562, 0.594] | 0.455 [0.443, 0.468] | 0.546 [0.531, 0.562] |
| six-head small ResNet, SGD, MGDA | 0.595 [0.574, 0.615] | 0.592 [0.557, 0.627] | 0.596 [0.572, 0.623] | 0.431 [0.410, 0.453] | 0.499 [0.473, 0.524] |
| six-head small ResNet, SGD, MGDA-GN | 0.591 [0.572, 0.610] | 0.784 [0.749, 0.820] | 0.491 [0.471, 0.511] | 0.443 [0.429, 0.459] | 0.567 [0.546, 0.587] |
| six-head small ResNet, SGD, MGDA-LN | 0.600 [0.588, 0.612] | 0.686 [0.671, 0.702] | 0.556 [0.540, 0.572] | 0.444 [0.433, 0.455] | 0.539 [0.528, 0.550] |
| six-head small ResNet, SGD, MGDA-LGN | 0.590 [0.566, 0.614] | 0.686 [0.643, 0.729] | 0.540 [0.511, 0.568] | 0.435 [0.414, 0.457] | 0.533 [0.506, 0.559] |
| six-head small ResNet, SGD, SVD-PGA | 0.544 [0.524, 0.563] | 0.847 [0.816, 0.878] | 0.387 [0.361, 0.412] | 0.417 [0.403, 0.430] | 0.559 [0.542, 0.575] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.575 [0.555, 0.595] | 0.800 [0.765, 0.835] | 0.458 [0.434, 0.483] | 0.433 [0.418, 0.449] | 0.562 [0.542, 0.582] |
| six-head small ResNet, SGD, UPGrad | 0.604 [0.591, 0.619] | 0.706 [0.678, 0.733] | 0.552 [0.535, 0.568] | 0.449 [0.436, 0.463] | 0.549 [0.532, 0.567] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 174 | 81 | 208 | 285 |
| six-head small ResNet, SGD, MGDA | 151 | 104 | 199 | 294 |
| six-head small ResNet, SGD, MGDA-GN | 200 | 55 | 251 | 242 |
| six-head small ResNet, SGD, MGDA-LN | 175 | 80 | 219 | 274 |
| six-head small ResNet, SGD, MGDA-LGN | 175 | 80 | 227 | 266 |
| six-head small ResNet, SGD, SVD-PGA | 216 | 39 | 302 | 191 |
| six-head small ResNet, SGD, OSNMF-PGA | 204 | 51 | 267 | 226 |
| six-head small ResNet, SGD, UPGrad | 180 | 75 | 221 | 272 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.684 [0.672, 0.696] | 0.680 [0.656, 0.703] | 0.686 [0.673, 0.701] | 0.428 [0.413, 0.442] | 0.525 [0.509, 0.541] |
| six-head small ResNet, SGD, MGDA | 0.689 [0.672, 0.705] | 0.590 [0.555, 0.629] | 0.724 [0.706, 0.741] | 0.424 [0.402, 0.446] | 0.493 [0.467, 0.519] |
| six-head small ResNet, SGD, MGDA-GN | 0.690 [0.676, 0.704] | 0.781 [0.742, 0.816] | 0.659 [0.644, 0.674] | 0.442 [0.426, 0.457] | 0.564 [0.543, 0.584] |
| six-head small ResNet, SGD, MGDA-LN | 0.680 [0.668, 0.691] | 0.684 [0.668, 0.699] | 0.679 [0.664, 0.693] | 0.424 [0.411, 0.436] | 0.523 [0.510, 0.535] |
| six-head small ResNet, SGD, MGDA-LGN | 0.619 [0.598, 0.640] | 0.684 [0.641, 0.730] | 0.597 [0.574, 0.620] | 0.369 [0.349, 0.389] | 0.479 [0.454, 0.505] |
| six-head small ResNet, SGD, SVD-PGA | 0.602 [0.586, 0.617] | 0.844 [0.812, 0.871] | 0.519 [0.501, 0.536] | 0.377 [0.365, 0.389] | 0.521 [0.504, 0.537] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.629 [0.615, 0.644] | 0.797 [0.762, 0.832] | 0.571 [0.555, 0.588] | 0.391 [0.378, 0.404] | 0.524 [0.506, 0.543] |
| six-head small ResNet, SGD, UPGrad | 0.659 [0.646, 0.672] | 0.703 [0.672, 0.730] | 0.644 [0.629, 0.659] | 0.405 [0.391, 0.419] | 0.514 [0.496, 0.531] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 174 | 82 | 233 | 509 |
| six-head small ResNet, SGD, MGDA | 151 | 105 | 205 | 537 |
| six-head small ResNet, SGD, MGDA-GN | 200 | 56 | 253 | 489 |
| six-head small ResNet, SGD, MGDA-LN | 175 | 81 | 238 | 504 |
| six-head small ResNet, SGD, MGDA-LGN | 175 | 81 | 299 | 443 |
| six-head small ResNet, SGD, SVD-PGA | 216 | 40 | 357 | 385 |
| six-head small ResNet, SGD, OSNMF-PGA | 204 | 52 | 318 | 424 |
| six-head small ResNet, SGD, UPGrad | 180 | 76 | 264 | 478 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.681 [0.670, 0.691] | 0.642 [0.630, 0.655] | 0.751 [0.731, 0.770] | 0.820 [0.808, 0.831] | 0.720 [0.710, 0.730] |
| six-head small ResNet, SGD, MGDA | 0.674 [0.662, 0.686] | 0.670 [0.655, 0.684] | 0.681 [0.662, 0.701] | 0.788 [0.777, 0.799] | 0.724 [0.712, 0.735] |
| six-head small ResNet, SGD, MGDA-GN | 0.683 [0.667, 0.698] | 0.653 [0.633, 0.673] | 0.737 [0.712, 0.762] | 0.814 [0.800, 0.829] | 0.725 [0.708, 0.740] |
| six-head small ResNet, SGD, MGDA-LN | 0.676 [0.662, 0.690] | 0.677 [0.659, 0.695] | 0.676 [0.654, 0.698] | 0.786 [0.774, 0.799] | 0.727 [0.714, 0.741] |
| six-head small ResNet, SGD, MGDA-LGN | 0.669 [0.654, 0.685] | 0.617 [0.597, 0.636] | 0.762 [0.737, 0.784] | 0.820 [0.805, 0.836] | 0.704 [0.688, 0.720] |
| six-head small ResNet, SGD, SVD-PGA | 0.664 [0.649, 0.678] | 0.625 [0.604, 0.644] | 0.734 [0.715, 0.756] | 0.806 [0.793, 0.819] | 0.704 [0.688, 0.718] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.674 [0.659, 0.689] | 0.648 [0.628, 0.669] | 0.720 [0.701, 0.740] | 0.804 [0.791, 0.816] | 0.718 [0.702, 0.733] |
| six-head small ResNet, SGD, UPGrad | 0.671 [0.659, 0.682] | 0.604 [0.590, 0.619] | 0.789 [0.770, 0.809] | 0.835 [0.821, 0.848] | 0.701 [0.689, 0.713] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 409 | 228 | 90 | 271 |
| six-head small ResNet, SGD, MGDA | 427 | 210 | 115 | 246 |
| six-head small ResNet, SGD, MGDA-GN | 416 | 221 | 95 | 266 |
| six-head small ResNet, SGD, MGDA-LN | 431 | 206 | 117 | 244 |
| six-head small ResNet, SGD, MGDA-LGN | 393 | 244 | 86 | 275 |
| six-head small ResNet, SGD, SVD-PGA | 398 | 239 | 96 | 265 |
| six-head small ResNet, SGD, OSNMF-PGA | 413 | 224 | 101 | 260 |
| six-head small ResNet, SGD, UPGrad | 385 | 252 | 76 | 285 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.590 [0.576, 0.604] | 0.429 [0.409, 0.449] | 0.770 [0.750, 0.790] | 0.677 [0.657, 0.699] | 0.526 [0.507, 0.544] |
| six-head small ResNet, SGD, MGDA | 0.598 [0.584, 0.611] | 0.513 [0.492, 0.533] | 0.693 [0.673, 0.713] | 0.653 [0.636, 0.670] | 0.574 [0.558, 0.591] |
| six-head small ResNet, SGD, MGDA-GN | 0.599 [0.580, 0.618] | 0.462 [0.434, 0.492] | 0.753 [0.730, 0.776] | 0.678 [0.653, 0.703] | 0.550 [0.523, 0.575] |
| six-head small ResNet, SGD, MGDA-LN | 0.583 [0.565, 0.600] | 0.487 [0.460, 0.515] | 0.690 [0.668, 0.713] | 0.639 [0.618, 0.660] | 0.553 [0.529, 0.576] |
| six-head small ResNet, SGD, MGDA-LGN | 0.587 [0.568, 0.604] | 0.419 [0.391, 0.444] | 0.776 [0.750, 0.798] | 0.678 [0.649, 0.704] | 0.518 [0.493, 0.542] |
| six-head small ResNet, SGD, SVD-PGA | 0.576 [0.557, 0.594] | 0.422 [0.394, 0.447] | 0.750 [0.730, 0.770] | 0.655 [0.630, 0.679] | 0.513 [0.486, 0.538] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.598 [0.582, 0.614] | 0.480 [0.455, 0.505] | 0.730 [0.710, 0.750] | 0.667 [0.647, 0.687] | 0.558 [0.536, 0.580] |
| six-head small ResNet, SGD, UPGrad | 0.572 [0.557, 0.587] | 0.364 [0.341, 0.386] | 0.807 [0.787, 0.827] | 0.679 [0.654, 0.703] | 0.474 [0.451, 0.498] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 170 | 226 | 81 | 271 |
| six-head small ResNet, SGD, MGDA | 203 | 193 | 108 | 244 |
| six-head small ResNet, SGD, MGDA-GN | 183 | 213 | 87 | 265 |
| six-head small ResNet, SGD, MGDA-LN | 193 | 203 | 109 | 243 |
| six-head small ResNet, SGD, MGDA-LGN | 166 | 230 | 79 | 273 |
| six-head small ResNet, SGD, SVD-PGA | 167 | 229 | 88 | 264 |
| six-head small ResNet, SGD, OSNMF-PGA | 190 | 206 | 95 | 257 |
| six-head small ResNet, SGD, UPGrad | 144 | 252 | 68 | 284 |
