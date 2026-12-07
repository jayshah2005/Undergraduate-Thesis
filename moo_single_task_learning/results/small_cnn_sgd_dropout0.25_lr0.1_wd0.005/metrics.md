# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.702 [0.685, 0.718] |
| six-head CNN, SGD, MGDA | 0.783 [0.766, 0.801] |
| six-head CNN, SGD, MGDA-GN | 0.831 [0.813, 0.849] |
| six-head CNN, SGD, MGDA-LN | 0.740 [0.719, 0.763] |
| six-head CNN, SGD, MGDA-LGN | 0.786 [0.767, 0.804] |
| six-head CNN, SGD, SVD-PGA | 0.786 [0.768, 0.804] |
| six-head CNN, SGD, OSNMF-PGA | 0.813 [0.796, 0.830] |
| six-head CNN, SGD, UPGrad | 0.816 [0.797, 0.835] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.988 | 0.875 |
| six-head CNN, SGD, LS | Cab Franc | 0.464 | 0.674 |
| six-head CNN, SGD, LS | Chardonnay | 0.748 | 0.817 |
| six-head CNN, SGD, LS | Vidal | 0.612 | 0.483 |
| six-head CNN, SGD, MGDA | Baco | 0.823 | 0.962 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.736 | 0.692 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.964 | 0.923 |
| six-head CNN, SGD, MGDA | Vidal | 0.608 | 0.587 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.915 | 0.927 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.792 | 0.753 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.944 | 0.963 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.672 | 0.686 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.746 | 0.889 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.604 | 0.844 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.836 | 0.823 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.776 | 0.543 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.875 | 0.931 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.668 | 0.788 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.908 | 0.838 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.692 | 0.613 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.823 | 0.940 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.624 | 0.768 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.928 | 0.955 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.768 | 0.573 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.980 | 0.769 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.708 | 0.816 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.872 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.608 | 0.796 |
| six-head CNN, SGD, UPGrad | Baco | 0.875 | 0.897 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.676 | 0.812 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.976 | 0.949 |
| six-head CNN, SGD, UPGrad | Vidal | 0.736 | 0.632 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 245 | 0 | 0 | 3 |
| six-head CNN, SGD, LS | Cab Franc | 3 | 116 | 21 | 110 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 12 | 187 | 51 |
| six-head CNN, SGD, LS | Vidal | 32 | 44 | 21 | 153 |
| six-head CNN, SGD, MGDA | Baco | 204 | 1 | 0 | 43 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 184 | 11 | 55 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, MGDA | Vidal | 8 | 81 | 9 | 152 |
| six-head CNN, SGD, MGDA-GN | Baco | 227 | 0 | 0 | 21 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 198 | 7 | 45 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 3 | 236 | 11 |
| six-head CNN, SGD, MGDA-GN | Vidal | 18 | 62 | 2 | 168 |
| six-head CNN, SGD, MGDA-LN | Baco | 185 | 0 | 26 | 37 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 1 | 151 | 8 | 90 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 2 | 3 | 209 | 36 |
| six-head CNN, SGD, MGDA-LN | Vidal | 20 | 25 | 11 | 194 |
| six-head CNN, SGD, MGDA-LGN | Baco | 217 | 0 | 4 | 27 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 167 | 21 | 62 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 2 | 1 | 227 | 20 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 14 | 44 | 19 | 173 |
| six-head CNN, SGD, SVD-PGA | Baco | 204 | 1 | 3 | 40 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 1 | 156 | 2 | 91 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 1 | 5 | 232 | 12 |
| six-head CNN, SGD, SVD-PGA | Vidal | 11 | 41 | 6 | 192 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 243 | 0 | 2 | 3 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 26 | 177 | 18 | 29 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 4 | 0 | 239 | 7 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 43 | 40 | 15 | 152 |
| six-head CNN, SGD, UPGrad | Baco | 217 | 0 | 0 | 31 |
| six-head CNN, SGD, UPGrad | Cab Franc | 5 | 169 | 6 | 70 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, UPGrad | Vidal | 20 | 39 | 7 | 184 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.529 [0.515, 0.544] | 0.682 [0.663, 0.702] | 0.450 [0.430, 0.471] | 0.391 [0.380, 0.402] | 0.497 [0.485, 0.510] |
| six-head CNN, SGD, MGDA | 0.608 [0.590, 0.626] | 0.584 [0.549, 0.616] | 0.621 [0.600, 0.641] | 0.443 [0.422, 0.462] | 0.504 [0.480, 0.527] |
| six-head CNN, SGD, MGDA-GN | 0.623 [0.603, 0.643] | 0.592 [0.561, 0.624] | 0.639 [0.615, 0.663] | 0.459 [0.437, 0.482] | 0.517 [0.493, 0.539] |
| six-head CNN, SGD, MGDA-LN | 0.611 [0.592, 0.628] | 0.635 [0.604, 0.667] | 0.598 [0.574, 0.623] | 0.450 [0.431, 0.468] | 0.527 [0.505, 0.548] |
| six-head CNN, SGD, MGDA-LGN | 0.643 [0.627, 0.659] | 0.573 [0.545, 0.600] | 0.680 [0.659, 0.698] | 0.480 [0.461, 0.500] | 0.522 [0.500, 0.543] |
| six-head CNN, SGD, SVD-PGA | 0.572 [0.553, 0.590] | 0.667 [0.639, 0.690] | 0.523 [0.499, 0.548] | 0.420 [0.404, 0.435] | 0.515 [0.498, 0.533] |
| six-head CNN, SGD, OSNMF-PGA | 0.567 [0.548, 0.586] | 0.533 [0.506, 0.561] | 0.584 [0.560, 0.609] | 0.399 [0.381, 0.418] | 0.456 [0.436, 0.477] |
| six-head CNN, SGD, UPGrad | 0.575 [0.553, 0.596] | 0.671 [0.635, 0.706] | 0.525 [0.499, 0.552] | 0.422 [0.404, 0.441] | 0.518 [0.496, 0.541] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 81 | 271 | 222 |
| six-head CNN, SGD, MGDA | 149 | 106 | 187 | 306 |
| six-head CNN, SGD, MGDA-GN | 151 | 104 | 178 | 315 |
| six-head CNN, SGD, MGDA-LN | 162 | 93 | 198 | 295 |
| six-head CNN, SGD, MGDA-LGN | 146 | 109 | 158 | 335 |
| six-head CNN, SGD, SVD-PGA | 170 | 85 | 235 | 258 |
| six-head CNN, SGD, OSNMF-PGA | 136 | 119 | 205 | 288 |
| six-head CNN, SGD, UPGrad | 171 | 84 | 234 | 259 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.535 [0.523, 0.547] | 0.680 [0.660, 0.699] | 0.485 [0.470, 0.500] | 0.313 [0.304, 0.322] | 0.429 [0.417, 0.439] |
| six-head CNN, SGD, MGDA | 0.704 [0.691, 0.717] | 0.582 [0.547, 0.613] | 0.747 [0.733, 0.760] | 0.442 [0.423, 0.462] | 0.503 [0.479, 0.525] |
| six-head CNN, SGD, MGDA-GN | 0.712 [0.696, 0.726] | 0.590 [0.559, 0.617] | 0.755 [0.737, 0.772] | 0.453 [0.432, 0.475] | 0.513 [0.489, 0.534] |
| six-head CNN, SGD, MGDA-LN | 0.657 [0.638, 0.674] | 0.633 [0.602, 0.664] | 0.666 [0.643, 0.687] | 0.395 [0.375, 0.414] | 0.486 [0.464, 0.508] |
| six-head CNN, SGD, MGDA-LGN | 0.686 [0.671, 0.701] | 0.570 [0.539, 0.598] | 0.726 [0.708, 0.744] | 0.418 [0.398, 0.438] | 0.483 [0.460, 0.503] |
| six-head CNN, SGD, SVD-PGA | 0.614 [0.597, 0.631] | 0.664 [0.637, 0.688] | 0.597 [0.577, 0.619] | 0.362 [0.347, 0.378] | 0.469 [0.451, 0.486] |
| six-head CNN, SGD, OSNMF-PGA | 0.593 [0.577, 0.610] | 0.531 [0.504, 0.559] | 0.615 [0.594, 0.635] | 0.322 [0.307, 0.338] | 0.401 [0.382, 0.419] |
| six-head CNN, SGD, UPGrad | 0.675 [0.659, 0.691] | 0.668 [0.633, 0.703] | 0.678 [0.660, 0.695] | 0.417 [0.399, 0.437] | 0.514 [0.490, 0.537] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 82 | 382 | 360 |
| six-head CNN, SGD, MGDA | 149 | 107 | 188 | 554 |
| six-head CNN, SGD, MGDA-GN | 151 | 105 | 182 | 560 |
| six-head CNN, SGD, MGDA-LN | 162 | 94 | 248 | 494 |
| six-head CNN, SGD, MGDA-LGN | 146 | 110 | 203 | 539 |
| six-head CNN, SGD, SVD-PGA | 170 | 86 | 299 | 443 |
| six-head CNN, SGD, OSNMF-PGA | 136 | 120 | 286 | 456 |
| six-head CNN, SGD, UPGrad | 171 | 85 | 239 | 503 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.461 [0.448, 0.474] | 0.284 [0.265, 0.303] | 0.773 [0.756, 0.789] | 0.688 [0.665, 0.711] | 0.402 [0.381, 0.423] |
| six-head CNN, SGD, MGDA | 0.642 [0.628, 0.656] | 0.590 [0.573, 0.606] | 0.734 [0.709, 0.759] | 0.797 [0.781, 0.813] | 0.678 [0.664, 0.692] |
| six-head CNN, SGD, MGDA-GN | 0.637 [0.619, 0.653] | 0.551 [0.531, 0.571] | 0.789 [0.759, 0.820] | 0.822 [0.800, 0.844] | 0.660 [0.641, 0.677] |
| six-head CNN, SGD, MGDA-LN | 0.645 [0.629, 0.661] | 0.586 [0.564, 0.606] | 0.751 [0.726, 0.776] | 0.806 [0.789, 0.822] | 0.678 [0.660, 0.695] |
| six-head CNN, SGD, MGDA-LGN | 0.663 [0.649, 0.677] | 0.670 [0.650, 0.691] | 0.651 [0.634, 0.670] | 0.772 [0.762, 0.783] | 0.718 [0.703, 0.732] |
| six-head CNN, SGD, SVD-PGA | 0.663 [0.647, 0.679] | 0.628 [0.608, 0.647] | 0.726 [0.701, 0.753] | 0.802 [0.787, 0.818] | 0.704 [0.689, 0.720] |
| six-head CNN, SGD, OSNMF-PGA | 0.650 [0.635, 0.665] | 0.582 [0.562, 0.603] | 0.770 [0.748, 0.792] | 0.817 [0.801, 0.833] | 0.680 [0.664, 0.697] |
| six-head CNN, SGD, UPGrad | 0.632 [0.616, 0.647] | 0.611 [0.590, 0.630] | 0.670 [0.645, 0.698] | 0.766 [0.751, 0.782] | 0.679 [0.664, 0.695] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 181 | 456 | 82 | 279 |
| six-head CNN, SGD, MGDA | 376 | 261 | 96 | 265 |
| six-head CNN, SGD, MGDA-GN | 351 | 286 | 76 | 285 |
| six-head CNN, SGD, MGDA-LN | 373 | 264 | 90 | 271 |
| six-head CNN, SGD, MGDA-LGN | 427 | 210 | 126 | 235 |
| six-head CNN, SGD, SVD-PGA | 400 | 237 | 99 | 262 |
| six-head CNN, SGD, OSNMF-PGA | 371 | 266 | 83 | 278 |
| six-head CNN, SGD, UPGrad | 389 | 248 | 119 | 242 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.457 [0.445, 0.471] | 0.169 [0.152, 0.187] | 0.781 [0.761, 0.798] | 0.465 [0.432, 0.500] | 0.248 [0.224, 0.272] |
| six-head CNN, SGD, MGDA | 0.549 [0.533, 0.567] | 0.371 [0.351, 0.394] | 0.750 [0.722, 0.776] | 0.626 [0.598, 0.655] | 0.466 [0.444, 0.489] |
| six-head CNN, SGD, MGDA-GN | 0.543 [0.523, 0.564] | 0.308 [0.280, 0.336] | 0.807 [0.776, 0.838] | 0.642 [0.602, 0.685] | 0.416 [0.385, 0.446] |
| six-head CNN, SGD, MGDA-LN | 0.587 [0.567, 0.604] | 0.427 [0.402, 0.455] | 0.767 [0.741, 0.793] | 0.673 [0.645, 0.701] | 0.522 [0.498, 0.547] |
| six-head CNN, SGD, MGDA-LGN | 0.574 [0.556, 0.591] | 0.495 [0.467, 0.523] | 0.662 [0.642, 0.682] | 0.622 [0.604, 0.641] | 0.551 [0.528, 0.574] |
| six-head CNN, SGD, SVD-PGA | 0.571 [0.551, 0.591] | 0.419 [0.391, 0.447] | 0.741 [0.716, 0.770] | 0.646 [0.618, 0.675] | 0.508 [0.482, 0.535] |
| six-head CNN, SGD, OSNMF-PGA | 0.570 [0.551, 0.587] | 0.379 [0.354, 0.404] | 0.784 [0.761, 0.807] | 0.664 [0.634, 0.692] | 0.482 [0.456, 0.507] |
| six-head CNN, SGD, UPGrad | 0.535 [0.516, 0.555] | 0.402 [0.374, 0.427] | 0.685 [0.656, 0.713] | 0.589 [0.563, 0.617] | 0.477 [0.452, 0.502] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 67 | 329 | 77 | 275 |
| six-head CNN, SGD, MGDA | 147 | 249 | 88 | 264 |
| six-head CNN, SGD, MGDA-GN | 122 | 274 | 68 | 284 |
| six-head CNN, SGD, MGDA-LN | 169 | 227 | 82 | 270 |
| six-head CNN, SGD, MGDA-LGN | 196 | 200 | 119 | 233 |
| six-head CNN, SGD, SVD-PGA | 166 | 230 | 91 | 261 |
| six-head CNN, SGD, OSNMF-PGA | 150 | 246 | 76 | 276 |
| six-head CNN, SGD, UPGrad | 159 | 237 | 111 | 241 |
