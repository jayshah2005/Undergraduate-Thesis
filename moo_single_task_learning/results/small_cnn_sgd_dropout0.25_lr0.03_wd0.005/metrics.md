# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.842 [0.824, 0.859] |
| six-head CNN, SGD, MGDA | 0.839 [0.821, 0.856] |
| six-head CNN, SGD, MGDA-GN | 0.850 [0.834, 0.866] |
| six-head CNN, SGD, MGDA-LN | 0.829 [0.812, 0.846] |
| six-head CNN, SGD, MGDA-LGN | 0.862 [0.845, 0.879] |
| six-head CNN, SGD, SVD-PGA | 0.862 [0.846, 0.877] |
| six-head CNN, SGD, OSNMF-PGA | 0.844 [0.827, 0.861] |
| six-head CNN, SGD, UPGrad | 0.868 [0.854, 0.882] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.863 | 0.907 |
| six-head CNN, SGD, LS | Cab Franc | 0.836 | 0.886 |
| six-head CNN, SGD, LS | Chardonnay | 0.968 | 0.829 |
| six-head CNN, SGD, LS | Vidal | 0.700 | 0.748 |
| six-head CNN, SGD, MGDA | Baco | 1.000 | 0.984 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.612 | 0.797 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.924 | 0.963 |
| six-head CNN, SGD, MGDA | Vidal | 0.820 | 0.653 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.996 | 0.943 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.788 | 0.711 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.972 | 0.927 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.644 | 0.817 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.911 | 0.987 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.748 | 0.786 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.872 | 0.973 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.784 | 0.638 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.931 | 0.947 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.744 | 0.944 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.916 | 0.881 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.856 | 0.721 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.976 | 0.924 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.712 | 0.828 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.960 | 0.972 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.800 | 0.730 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.919 | 1.000 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.732 | 0.839 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.864 | 0.935 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.860 | 0.670 |
| six-head CNN, SGD, UPGrad | Baco | 0.875 | 0.982 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.872 | 0.784 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.964 | 0.992 |
| six-head CNN, SGD, UPGrad | Vidal | 0.760 | 0.742 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 214 | 0 | 11 | 23 |
| six-head CNN, SGD, LS | Cab Franc | 1 | 209 | 11 | 29 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, SGD, LS | Vidal | 21 | 26 | 28 | 175 |
| six-head CNN, SGD, MGDA | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 153 | 6 | 91 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 1 | 231 | 18 |
| six-head CNN, SGD, MGDA | Vidal | 4 | 38 | 3 | 205 |
| six-head CNN, SGD, MGDA-GN | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 2 | 197 | 18 | 33 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 2 | 2 | 243 | 3 |
| six-head CNN, SGD, MGDA-GN | Vidal | 11 | 78 | 0 | 161 |
| six-head CNN, SGD, MGDA-LN | Baco | 226 | 0 | 1 | 21 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 1 | 187 | 3 | 59 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 1 | 218 | 31 |
| six-head CNN, SGD, MGDA-LN | Vidal | 2 | 50 | 2 | 196 |
| six-head CNN, SGD, MGDA-LGN | Baco | 231 | 0 | 3 | 14 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 186 | 16 | 48 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 229 | 21 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 13 | 11 | 12 | 214 |
| six-head CNN, SGD, SVD-PGA | Baco | 242 | 0 | 1 | 5 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 6 | 178 | 5 | 61 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 2 | 0 | 240 | 8 |
| six-head CNN, SGD, SVD-PGA | Vidal | 12 | 37 | 1 | 200 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 228 | 0 | 8 | 12 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 183 | 6 | 61 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 216 | 33 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0 | 34 | 1 | 215 |
| six-head CNN, SGD, UPGrad | Baco | 217 | 1 | 0 | 30 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 218 | 2 | 30 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 3 | 241 | 6 |
| six-head CNN, SGD, UPGrad | Vidal | 4 | 56 | 0 | 190 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.604 [0.587, 0.622] | 0.647 [0.612, 0.682] | 0.582 [0.562, 0.602] | 0.445 [0.427, 0.462] | 0.527 [0.505, 0.549] |
| six-head CNN, SGD, MGDA | 0.614 [0.598, 0.628] | 0.580 [0.549, 0.612] | 0.631 [0.613, 0.647] | 0.448 [0.431, 0.466] | 0.506 [0.485, 0.526] |
| six-head CNN, SGD, MGDA-GN | 0.610 [0.596, 0.623] | 0.561 [0.541, 0.580] | 0.635 [0.617, 0.653] | 0.443 [0.428, 0.457] | 0.495 [0.480, 0.510] |
| six-head CNN, SGD, MGDA-LN | 0.644 [0.628, 0.660] | 0.612 [0.588, 0.635] | 0.661 [0.641, 0.682] | 0.483 [0.465, 0.502] | 0.540 [0.521, 0.557] |
| six-head CNN, SGD, MGDA-LGN | 0.568 [0.547, 0.590] | 0.675 [0.639, 0.714] | 0.513 [0.489, 0.540] | 0.417 [0.400, 0.437] | 0.516 [0.493, 0.540] |
| six-head CNN, SGD, SVD-PGA | 0.632 [0.615, 0.650] | 0.667 [0.631, 0.702] | 0.615 [0.594, 0.633] | 0.472 [0.454, 0.490] | 0.553 [0.530, 0.575] |
| six-head CNN, SGD, OSNMF-PGA | 0.588 [0.571, 0.604] | 0.710 [0.678, 0.737] | 0.525 [0.505, 0.544] | 0.436 [0.421, 0.450] | 0.540 [0.522, 0.557] |
| six-head CNN, SGD, UPGrad | 0.580 [0.563, 0.599] | 0.710 [0.678, 0.741] | 0.513 [0.491, 0.535] | 0.430 [0.415, 0.446] | 0.536 [0.516, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 90 | 206 | 287 |
| six-head CNN, SGD, MGDA | 148 | 107 | 182 | 311 |
| six-head CNN, SGD, MGDA-GN | 143 | 112 | 180 | 313 |
| six-head CNN, SGD, MGDA-LN | 156 | 99 | 167 | 326 |
| six-head CNN, SGD, MGDA-LGN | 172 | 83 | 240 | 253 |
| six-head CNN, SGD, SVD-PGA | 170 | 85 | 190 | 303 |
| six-head CNN, SGD, OSNMF-PGA | 181 | 74 | 234 | 259 |
| six-head CNN, SGD, UPGrad | 181 | 74 | 240 | 253 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.679 [0.663, 0.694] | 0.645 [0.609, 0.680] | 0.691 [0.674, 0.708] | 0.419 [0.400, 0.437] | 0.508 [0.484, 0.529] |
| six-head CNN, SGD, MGDA | 0.678 [0.662, 0.692] | 0.578 [0.547, 0.609] | 0.713 [0.695, 0.729] | 0.410 [0.390, 0.429] | 0.480 [0.459, 0.500] |
| six-head CNN, SGD, MGDA-GN | 0.698 [0.687, 0.708] | 0.559 [0.539, 0.578] | 0.747 [0.733, 0.759] | 0.432 [0.416, 0.447] | 0.487 [0.471, 0.502] |
| six-head CNN, SGD, MGDA-LN | 0.706 [0.692, 0.720] | 0.609 [0.582, 0.633] | 0.740 [0.722, 0.757] | 0.447 [0.428, 0.467] | 0.516 [0.496, 0.534] |
| six-head CNN, SGD, MGDA-LGN | 0.610 [0.593, 0.627] | 0.672 [0.637, 0.711] | 0.589 [0.570, 0.606] | 0.361 [0.345, 0.377] | 0.469 [0.448, 0.492] |
| six-head CNN, SGD, SVD-PGA | 0.677 [0.660, 0.693] | 0.664 [0.629, 0.695] | 0.682 [0.663, 0.701] | 0.419 [0.399, 0.438] | 0.514 [0.490, 0.537] |
| six-head CNN, SGD, OSNMF-PGA | 0.682 [0.669, 0.695] | 0.707 [0.680, 0.734] | 0.674 [0.659, 0.689] | 0.428 [0.413, 0.443] | 0.533 [0.515, 0.551] |
| six-head CNN, SGD, UPGrad | 0.644 [0.627, 0.661] | 0.707 [0.676, 0.738] | 0.623 [0.602, 0.644] | 0.393 [0.376, 0.410] | 0.505 [0.485, 0.525] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 91 | 229 | 513 |
| six-head CNN, SGD, MGDA | 148 | 108 | 213 | 529 |
| six-head CNN, SGD, MGDA-GN | 143 | 113 | 188 | 554 |
| six-head CNN, SGD, MGDA-LN | 156 | 100 | 193 | 549 |
| six-head CNN, SGD, MGDA-LGN | 172 | 84 | 305 | 437 |
| six-head CNN, SGD, SVD-PGA | 170 | 86 | 236 | 506 |
| six-head CNN, SGD, OSNMF-PGA | 181 | 75 | 242 | 500 |
| six-head CNN, SGD, UPGrad | 181 | 75 | 280 | 462 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.685 [0.670, 0.700] | 0.716 [0.697, 0.735] | 0.632 [0.609, 0.654] | 0.774 [0.763, 0.786] | 0.744 [0.731, 0.758] |
| six-head CNN, SGD, MGDA | 0.658 [0.644, 0.673] | 0.651 [0.634, 0.669] | 0.670 [0.645, 0.698] | 0.777 [0.764, 0.792] | 0.709 [0.696, 0.723] |
| six-head CNN, SGD, MGDA-GN | 0.650 [0.640, 0.659] | 0.590 [0.581, 0.600] | 0.756 [0.737, 0.773] | 0.810 [0.798, 0.822] | 0.683 [0.674, 0.692] |
| six-head CNN, SGD, MGDA-LN | 0.698 [0.685, 0.710] | 0.680 [0.664, 0.695] | 0.731 [0.709, 0.751] | 0.817 [0.805, 0.829] | 0.742 [0.730, 0.753] |
| six-head CNN, SGD, MGDA-LGN | 0.657 [0.641, 0.674] | 0.653 [0.633, 0.673] | 0.665 [0.637, 0.693] | 0.775 [0.759, 0.791] | 0.709 [0.694, 0.724] |
| six-head CNN, SGD, SVD-PGA | 0.661 [0.647, 0.675] | 0.644 [0.628, 0.661] | 0.693 [0.670, 0.717] | 0.787 [0.773, 0.800] | 0.708 [0.695, 0.721] |
| six-head CNN, SGD, OSNMF-PGA | 0.672 [0.660, 0.685] | 0.680 [0.664, 0.695] | 0.659 [0.637, 0.684] | 0.779 [0.766, 0.792] | 0.726 [0.715, 0.737] |
| six-head CNN, SGD, UPGrad | 0.646 [0.632, 0.659] | 0.590 [0.571, 0.608] | 0.745 [0.723, 0.765] | 0.803 [0.789, 0.817] | 0.681 [0.666, 0.695] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 456 | 181 | 133 | 228 |
| six-head CNN, SGD, MGDA | 415 | 222 | 119 | 242 |
| six-head CNN, SGD, MGDA-GN | 376 | 261 | 88 | 273 |
| six-head CNN, SGD, MGDA-LN | 433 | 204 | 97 | 264 |
| six-head CNN, SGD, MGDA-LGN | 416 | 221 | 121 | 240 |
| six-head CNN, SGD, SVD-PGA | 410 | 227 | 111 | 250 |
| six-head CNN, SGD, OSNMF-PGA | 433 | 204 | 123 | 238 |
| six-head CNN, SGD, UPGrad | 376 | 261 | 92 | 269 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.595 [0.576, 0.614] | 0.553 [0.523, 0.581] | 0.642 [0.619, 0.665] | 0.635 [0.615, 0.654] | 0.591 [0.568, 0.612] |
| six-head CNN, SGD, MGDA | 0.560 [0.541, 0.579] | 0.449 [0.422, 0.477] | 0.685 [0.659, 0.710] | 0.616 [0.592, 0.640] | 0.520 [0.496, 0.544] |
| six-head CNN, SGD, MGDA-GN | 0.549 [0.537, 0.561] | 0.348 [0.333, 0.364] | 0.776 [0.756, 0.793] | 0.636 [0.614, 0.658] | 0.450 [0.435, 0.467] |
| six-head CNN, SGD, MGDA-LN | 0.618 [0.603, 0.632] | 0.503 [0.480, 0.525] | 0.747 [0.724, 0.767] | 0.691 [0.671, 0.711] | 0.582 [0.563, 0.601] |
| six-head CNN, SGD, MGDA-LGN | 0.571 [0.552, 0.591] | 0.475 [0.447, 0.503] | 0.679 [0.651, 0.710] | 0.625 [0.601, 0.650] | 0.539 [0.515, 0.564] |
| six-head CNN, SGD, SVD-PGA | 0.571 [0.555, 0.587] | 0.449 [0.427, 0.472] | 0.707 [0.685, 0.730] | 0.633 [0.612, 0.655] | 0.526 [0.505, 0.547] |
| six-head CNN, SGD, OSNMF-PGA | 0.580 [0.564, 0.596] | 0.497 [0.475, 0.520] | 0.673 [0.648, 0.696] | 0.631 [0.611, 0.652] | 0.556 [0.538, 0.577] |
| six-head CNN, SGD, UPGrad | 0.552 [0.536, 0.570] | 0.366 [0.341, 0.391] | 0.761 [0.741, 0.784] | 0.633 [0.609, 0.659] | 0.464 [0.438, 0.489] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 219 | 177 | 126 | 226 |
| six-head CNN, SGD, MGDA | 178 | 218 | 111 | 241 |
| six-head CNN, SGD, MGDA-GN | 138 | 258 | 79 | 273 |
| six-head CNN, SGD, MGDA-LN | 199 | 197 | 89 | 263 |
| six-head CNN, SGD, MGDA-LGN | 188 | 208 | 113 | 239 |
| six-head CNN, SGD, SVD-PGA | 178 | 218 | 103 | 249 |
| six-head CNN, SGD, OSNMF-PGA | 197 | 199 | 115 | 237 |
| six-head CNN, SGD, UPGrad | 145 | 251 | 84 | 268 |
