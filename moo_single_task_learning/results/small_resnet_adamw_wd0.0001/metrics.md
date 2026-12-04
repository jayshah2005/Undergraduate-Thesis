# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.888 [0.872, 0.903] |
| six-head small ResNet, AdamW, MGDA | 0.855 [0.836, 0.873] |
| six-head small ResNet, AdamW, MGDA-GN | 0.864 [0.854, 0.874] |
| six-head small ResNet, AdamW, MGDA-LN | 0.780 [0.765, 0.793] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.827 [0.808, 0.846] |
| six-head small ResNet, AdamW, SVD-PGA | 0.830 [0.816, 0.844] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.871 [0.857, 0.885] |
| six-head small ResNet, AdamW, UPGrad | 0.928 [0.916, 0.941] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.827 | 0.990 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.848 | 0.942 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.932 | 0.987 |
| six-head small ResNet, AdamW, LS | Vidal | 0.944 | 0.715 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.875 | 1.000 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.776 | 0.812 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.988 | 0.936 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.780 | 0.701 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.879 | 0.739 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.796 | 0.980 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.996 | 0.896 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.784 | 0.883 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.919 | 0.912 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.944 | 0.610 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.808 | 0.882 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.448 | 0.848 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.919 | 0.950 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.756 | 0.747 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.980 | 0.881 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.652 | 0.718 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.883 | 0.961 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.932 | 0.628 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.780 | 0.970 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.724 | 0.914 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.927 | 0.793 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.872 | 0.858 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.984 | 0.901 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.700 | 0.967 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.996 | 0.984 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.812 | 0.914 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.992 | 0.996 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.912 | 0.826 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 205 | 0 | 1 | 42 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 212 | 1 | 37 |
| six-head small ResNet, AdamW, LS | Chardonnay | 1 | 1 | 233 | 15 |
| six-head small ResNet, AdamW, LS | Vidal | 1 | 12 | 1 | 236 |
| six-head small ResNet, AdamW, MGDA | Baco | 217 | 0 | 2 | 29 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 194 | 5 | 51 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0 | 45 | 10 | 195 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 218 | 0 | 12 | 18 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 30 | 199 | 14 | 7 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 249 | 1 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 47 | 4 | 3 | 196 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 228 | 0 | 12 | 8 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 2 | 236 | 3 | 9 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 1 | 44 | 202 | 3 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 19 | 107 | 12 | 112 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 228 | 1 | 2 | 17 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 1 | 189 | 17 | 43 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 1 | 0 | 245 | 4 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 10 | 63 | 14 | 163 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 219 | 26 | 1 | 2 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0 | 233 | 4 | 13 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 4 | 49 | 195 | 2 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 5 | 63 | 1 | 181 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 230 | 5 | 13 | 0 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 23 | 218 | 4 | 5 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 3 | 0 | 246 | 1 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 34 | 31 | 10 | 175 |
| six-head small ResNet, AdamW, UPGrad | Baco | 247 | 0 | 0 | 1 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0 | 203 | 1 | 46 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0 | 1 | 248 | 1 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 4 | 18 | 0 | 228 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.557 [0.544, 0.571] | 0.663 [0.635, 0.686] | 0.503 [0.487, 0.519] | 0.408 [0.396, 0.420] | 0.505 [0.489, 0.520] |
| six-head small ResNet, AdamW, MGDA | 0.612 [0.594, 0.630] | 0.569 [0.533, 0.604] | 0.635 [0.615, 0.655] | 0.446 [0.425, 0.466] | 0.500 [0.474, 0.524] |
| six-head small ResNet, AdamW, MGDA-GN | 0.611 [0.599, 0.624] | 0.678 [0.663, 0.694] | 0.576 [0.560, 0.594] | 0.453 [0.442, 0.465] | 0.543 [0.531, 0.555] |
| six-head small ResNet, AdamW, MGDA-LN | 0.568 [0.549, 0.588] | 0.698 [0.663, 0.733] | 0.501 [0.479, 0.523] | 0.420 [0.403, 0.437] | 0.524 [0.502, 0.546] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.557 [0.540, 0.575] | 0.678 [0.647, 0.710] | 0.495 [0.475, 0.515] | 0.410 [0.395, 0.424] | 0.511 [0.493, 0.529] |
| six-head small ResNet, AdamW, SVD-PGA | 0.556 [0.540, 0.572] | 0.714 [0.690, 0.733] | 0.475 [0.454, 0.497] | 0.413 [0.400, 0.425] | 0.523 [0.509, 0.537] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.529 [0.519, 0.540] | 0.686 [0.671, 0.698] | 0.448 [0.434, 0.462] | 0.391 [0.383, 0.399] | 0.499 [0.489, 0.507] |
| six-head small ResNet, AdamW, UPGrad | 0.600 [0.587, 0.614] | 0.706 [0.686, 0.725] | 0.546 [0.529, 0.562] | 0.446 [0.435, 0.458] | 0.546 [0.533, 0.560] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 169 | 86 | 245 | 248 |
| six-head small ResNet, AdamW, MGDA | 145 | 110 | 180 | 313 |
| six-head small ResNet, AdamW, MGDA-GN | 173 | 82 | 209 | 284 |
| six-head small ResNet, AdamW, MGDA-LN | 178 | 77 | 246 | 247 |
| six-head small ResNet, AdamW, MGDA-LGN | 173 | 82 | 249 | 244 |
| six-head small ResNet, AdamW, SVD-PGA | 182 | 73 | 259 | 234 |
| six-head small ResNet, AdamW, OSNMF-PGA | 175 | 80 | 272 | 221 |
| six-head small ResNet, AdamW, UPGrad | 180 | 75 | 224 | 269 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.634 [0.621, 0.647] | 0.660 [0.633, 0.684] | 0.625 [0.609, 0.642] | 0.378 [0.365, 0.391] | 0.481 [0.464, 0.496] |
| six-head small ResNet, AdamW, MGDA | 0.683 [0.667, 0.698] | 0.566 [0.531, 0.602] | 0.724 [0.706, 0.741] | 0.414 [0.393, 0.436] | 0.479 [0.453, 0.502] |
| six-head small ResNet, AdamW, MGDA-GN | 0.705 [0.695, 0.715] | 0.676 [0.660, 0.691] | 0.716 [0.704, 0.728] | 0.451 [0.439, 0.463] | 0.541 [0.529, 0.553] |
| six-head small ResNet, AdamW, MGDA-LN | 0.656 [0.640, 0.672] | 0.695 [0.660, 0.730] | 0.643 [0.624, 0.660] | 0.402 [0.385, 0.420] | 0.509 [0.488, 0.532] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.631 [0.616, 0.647] | 0.676 [0.645, 0.703] | 0.616 [0.597, 0.635] | 0.378 [0.362, 0.393] | 0.485 [0.466, 0.503] |
| six-head small ResNet, AdamW, SVD-PGA | 0.634 [0.621, 0.648] | 0.711 [0.688, 0.734] | 0.608 [0.590, 0.624] | 0.385 [0.372, 0.397] | 0.499 [0.484, 0.514] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.642 [0.632, 0.650] | 0.684 [0.668, 0.695] | 0.628 [0.616, 0.639] | 0.388 [0.379, 0.396] | 0.495 [0.485, 0.504] |
| six-head small ResNet, AdamW, UPGrad | 0.638 [0.625, 0.651] | 0.703 [0.684, 0.723] | 0.616 [0.600, 0.631] | 0.387 [0.376, 0.399] | 0.499 [0.486, 0.513] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 169 | 87 | 278 | 464 |
| six-head small ResNet, AdamW, MGDA | 145 | 111 | 205 | 537 |
| six-head small ResNet, AdamW, MGDA-GN | 173 | 83 | 211 | 531 |
| six-head small ResNet, AdamW, MGDA-LN | 178 | 78 | 265 | 477 |
| six-head small ResNet, AdamW, MGDA-LGN | 173 | 83 | 285 | 457 |
| six-head small ResNet, AdamW, SVD-PGA | 182 | 74 | 291 | 451 |
| six-head small ResNet, AdamW, OSNMF-PGA | 175 | 81 | 276 | 466 |
| six-head small ResNet, AdamW, UPGrad | 180 | 76 | 285 | 457 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.682 [0.668, 0.695] | 0.639 [0.622, 0.655] | 0.759 [0.737, 0.781] | 0.824 [0.810, 0.838] | 0.720 [0.707, 0.732] |
| six-head small ResNet, AdamW, MGDA | 0.645 [0.629, 0.661] | 0.619 [0.598, 0.637] | 0.693 [0.665, 0.723] | 0.780 [0.764, 0.798] | 0.690 [0.674, 0.705] |
| six-head small ResNet, AdamW, MGDA-GN | 0.677 [0.663, 0.691] | 0.664 [0.647, 0.681] | 0.701 [0.679, 0.723] | 0.797 [0.784, 0.809] | 0.724 [0.711, 0.738] |
| six-head small ResNet, AdamW, MGDA-LN | 0.684 [0.671, 0.697] | 0.688 [0.670, 0.703] | 0.679 [0.657, 0.704] | 0.791 [0.778, 0.803] | 0.736 [0.723, 0.747] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.669 [0.653, 0.684] | 0.653 [0.633, 0.673] | 0.698 [0.670, 0.723] | 0.792 [0.777, 0.808] | 0.716 [0.701, 0.731] |
| six-head small ResNet, AdamW, SVD-PGA | 0.676 [0.661, 0.691] | 0.642 [0.623, 0.659] | 0.737 [0.712, 0.762] | 0.812 [0.797, 0.827] | 0.717 [0.702, 0.731] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.686 [0.674, 0.698] | 0.637 [0.623, 0.651] | 0.773 [0.751, 0.795] | 0.832 [0.817, 0.847] | 0.722 [0.710, 0.733] |
| six-head small ResNet, AdamW, UPGrad | 0.660 [0.650, 0.670] | 0.619 [0.606, 0.631] | 0.734 [0.720, 0.748] | 0.804 [0.795, 0.813] | 0.699 [0.690, 0.709] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 407 | 230 | 87 | 274 |
| six-head small ResNet, AdamW, MGDA | 394 | 243 | 111 | 250 |
| six-head small ResNet, AdamW, MGDA-GN | 423 | 214 | 108 | 253 |
| six-head small ResNet, AdamW, MGDA-LN | 438 | 199 | 116 | 245 |
| six-head small ResNet, AdamW, MGDA-LGN | 416 | 221 | 109 | 252 |
| six-head small ResNet, AdamW, SVD-PGA | 409 | 228 | 95 | 266 |
| six-head small ResNet, AdamW, OSNMF-PGA | 406 | 231 | 82 | 279 |
| six-head small ResNet, AdamW, UPGrad | 394 | 243 | 96 | 265 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.591 [0.575, 0.608] | 0.424 [0.399, 0.449] | 0.778 [0.756, 0.801] | 0.683 [0.658, 0.710] | 0.523 [0.500, 0.547] |
| six-head small ResNet, AdamW, MGDA | 0.541 [0.519, 0.564] | 0.391 [0.361, 0.422] | 0.710 [0.679, 0.739] | 0.603 [0.570, 0.636] | 0.475 [0.445, 0.504] |
| six-head small ResNet, AdamW, MGDA-GN | 0.591 [0.574, 0.607] | 0.482 [0.457, 0.508] | 0.713 [0.690, 0.736] | 0.654 [0.632, 0.676] | 0.555 [0.534, 0.576] |
| six-head small ResNet, AdamW, MGDA-LN | 0.594 [0.576, 0.611] | 0.503 [0.477, 0.528] | 0.696 [0.670, 0.722] | 0.650 [0.630, 0.671] | 0.567 [0.545, 0.589] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.594 [0.575, 0.612] | 0.490 [0.462, 0.518] | 0.710 [0.682, 0.736] | 0.655 [0.630, 0.679] | 0.561 [0.536, 0.584] |
| six-head small ResNet, AdamW, SVD-PGA | 0.587 [0.568, 0.606] | 0.439 [0.412, 0.467] | 0.753 [0.727, 0.778] | 0.667 [0.641, 0.693] | 0.530 [0.504, 0.555] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.595 [0.578, 0.610] | 0.419 [0.396, 0.439] | 0.793 [0.767, 0.815] | 0.695 [0.668, 0.720] | 0.523 [0.500, 0.543] |
| six-head small ResNet, AdamW, UPGrad | 0.563 [0.549, 0.576] | 0.394 [0.376, 0.414] | 0.753 [0.739, 0.767] | 0.642 [0.623, 0.660] | 0.488 [0.470, 0.507] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 168 | 228 | 78 | 274 |
| six-head small ResNet, AdamW, MGDA | 155 | 241 | 102 | 250 |
| six-head small ResNet, AdamW, MGDA-GN | 191 | 205 | 101 | 251 |
| six-head small ResNet, AdamW, MGDA-LN | 199 | 197 | 107 | 245 |
| six-head small ResNet, AdamW, MGDA-LGN | 194 | 202 | 102 | 250 |
| six-head small ResNet, AdamW, SVD-PGA | 174 | 222 | 87 | 265 |
| six-head small ResNet, AdamW, OSNMF-PGA | 166 | 230 | 73 | 279 |
| six-head small ResNet, AdamW, UPGrad | 156 | 240 | 87 | 265 |
