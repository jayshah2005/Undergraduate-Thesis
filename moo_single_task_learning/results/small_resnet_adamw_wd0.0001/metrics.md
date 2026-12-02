# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.888 [0.872, 0.903] |
| six-head small ResNet, AdamW, MGDA | 0.855 [0.836, 0.873] |
| six-head small ResNet, AdamW, MGDA-GN | 0.864 [0.854, 0.874] |
| six-head small ResNet, AdamW, MGDA-LN | 0.780 [0.765, 0.793] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.841 [0.823, 0.860] |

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
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.919 | 0.927 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.764 | 0.813 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.980 | 0.875 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.700 | 0.738 |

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
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 1 | 191 | 17 | 41 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 1 | 0 | 245 | 4 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 16 | 43 | 16 | 175 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.557 [0.544, 0.571] | 0.663 [0.635, 0.686] | 0.503 [0.487, 0.519] | 0.408 [0.396, 0.420] | 0.505 [0.489, 0.520] |
| six-head small ResNet, AdamW, MGDA | 0.612 [0.594, 0.630] | 0.569 [0.533, 0.604] | 0.635 [0.615, 0.655] | 0.446 [0.425, 0.466] | 0.500 [0.474, 0.524] |
| six-head small ResNet, AdamW, MGDA-GN | 0.611 [0.599, 0.624] | 0.678 [0.663, 0.694] | 0.576 [0.560, 0.594] | 0.453 [0.442, 0.465] | 0.543 [0.531, 0.555] |
| six-head small ResNet, AdamW, MGDA-LN | 0.568 [0.549, 0.588] | 0.698 [0.663, 0.733] | 0.501 [0.479, 0.523] | 0.420 [0.403, 0.437] | 0.524 [0.502, 0.546] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.520 [0.504, 0.536] | 0.702 [0.675, 0.733] | 0.426 [0.406, 0.444] | 0.387 [0.375, 0.400] | 0.499 [0.482, 0.516] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 169 | 86 | 245 | 248 |
| six-head small ResNet, AdamW, MGDA | 145 | 110 | 180 | 313 |
| six-head small ResNet, AdamW, MGDA-GN | 173 | 82 | 209 | 284 |
| six-head small ResNet, AdamW, MGDA-LN | 178 | 77 | 246 | 247 |
| six-head small ResNet, AdamW, MGDA-LGN | 179 | 76 | 283 | 210 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.634 [0.621, 0.647] | 0.660 [0.633, 0.684] | 0.625 [0.609, 0.642] | 0.378 [0.365, 0.391] | 0.481 [0.464, 0.496] |
| six-head small ResNet, AdamW, MGDA | 0.683 [0.667, 0.698] | 0.566 [0.531, 0.602] | 0.724 [0.706, 0.741] | 0.414 [0.393, 0.436] | 0.479 [0.453, 0.502] |
| six-head small ResNet, AdamW, MGDA-GN | 0.705 [0.695, 0.715] | 0.676 [0.660, 0.691] | 0.716 [0.704, 0.728] | 0.451 [0.439, 0.463] | 0.541 [0.529, 0.553] |
| six-head small ResNet, AdamW, MGDA-LN | 0.656 [0.640, 0.672] | 0.695 [0.660, 0.730] | 0.643 [0.624, 0.660] | 0.402 [0.385, 0.420] | 0.509 [0.488, 0.532] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.559 [0.544, 0.574] | 0.699 [0.672, 0.727] | 0.511 [0.495, 0.528] | 0.330 [0.318, 0.342] | 0.449 [0.432, 0.465] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 169 | 87 | 278 | 464 |
| six-head small ResNet, AdamW, MGDA | 145 | 111 | 205 | 537 |
| six-head small ResNet, AdamW, MGDA-GN | 173 | 83 | 211 | 531 |
| six-head small ResNet, AdamW, MGDA-LN | 178 | 78 | 265 | 477 |
| six-head small ResNet, AdamW, MGDA-LGN | 179 | 77 | 363 | 379 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.682 [0.668, 0.695] | 0.639 [0.622, 0.655] | 0.759 [0.737, 0.781] | 0.824 [0.810, 0.838] | 0.720 [0.707, 0.732] |
| six-head small ResNet, AdamW, MGDA | 0.645 [0.629, 0.661] | 0.619 [0.598, 0.637] | 0.693 [0.665, 0.723] | 0.780 [0.764, 0.798] | 0.690 [0.674, 0.705] |
| six-head small ResNet, AdamW, MGDA-GN | 0.677 [0.663, 0.691] | 0.664 [0.647, 0.681] | 0.701 [0.679, 0.723] | 0.797 [0.784, 0.809] | 0.724 [0.711, 0.738] |
| six-head small ResNet, AdamW, MGDA-LN | 0.684 [0.671, 0.697] | 0.688 [0.670, 0.703] | 0.679 [0.657, 0.704] | 0.791 [0.778, 0.803] | 0.736 [0.723, 0.747] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.646 [0.628, 0.663] | 0.581 [0.559, 0.603] | 0.762 [0.734, 0.789] | 0.811 [0.793, 0.830] | 0.677 [0.659, 0.695] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 407 | 230 | 87 | 274 |
| six-head small ResNet, AdamW, MGDA | 394 | 243 | 111 | 250 |
| six-head small ResNet, AdamW, MGDA-GN | 423 | 214 | 108 | 253 |
| six-head small ResNet, AdamW, MGDA-LN | 438 | 199 | 116 | 245 |
| six-head small ResNet, AdamW, MGDA-LGN | 370 | 267 | 86 | 275 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.591 [0.575, 0.608] | 0.424 [0.399, 0.449] | 0.778 [0.756, 0.801] | 0.683 [0.658, 0.710] | 0.523 [0.500, 0.547] |
| six-head small ResNet, AdamW, MGDA | 0.541 [0.519, 0.564] | 0.391 [0.361, 0.422] | 0.710 [0.679, 0.739] | 0.603 [0.570, 0.636] | 0.475 [0.445, 0.504] |
| six-head small ResNet, AdamW, MGDA-GN | 0.591 [0.574, 0.607] | 0.482 [0.457, 0.508] | 0.713 [0.690, 0.736] | 0.654 [0.632, 0.676] | 0.555 [0.534, 0.576] |
| six-head small ResNet, AdamW, MGDA-LN | 0.594 [0.576, 0.611] | 0.503 [0.477, 0.528] | 0.696 [0.670, 0.722] | 0.650 [0.630, 0.671] | 0.567 [0.545, 0.589] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.564 [0.543, 0.584] | 0.376 [0.346, 0.407] | 0.776 [0.747, 0.804] | 0.654 [0.619, 0.685] | 0.478 [0.446, 0.507] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 168 | 228 | 78 | 274 |
| six-head small ResNet, AdamW, MGDA | 155 | 241 | 102 | 250 |
| six-head small ResNet, AdamW, MGDA-GN | 191 | 205 | 101 | 251 |
| six-head small ResNet, AdamW, MGDA-LN | 199 | 197 | 107 | 245 |
| six-head small ResNet, AdamW, MGDA-LGN | 149 | 247 | 79 | 273 |
