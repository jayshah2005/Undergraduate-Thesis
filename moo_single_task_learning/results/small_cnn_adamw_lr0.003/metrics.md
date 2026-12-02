# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.865 [0.850, 0.879] |
| six-head CNN, AdamW, MGDA | 0.805 [0.787, 0.822] |
| six-head CNN, AdamW, MGDA-GN | 0.791 [0.775, 0.807] |
| six-head CNN, AdamW, MGDA-LN | 0.804 [0.787, 0.822] |
| six-head CNN, AdamW, MGDA-LGN | 0.876 [0.859, 0.892] |
| six-head CNN, AdamW, SVD-PGA | 0.781 [0.765, 0.798] |
| six-head CNN, AdamW, OSNMF-PGA | 0.746 [0.728, 0.764] |
| six-head CNN, AdamW, UPGrad | 0.878 [0.868, 0.889] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.859 | 0.884 |
| six-head CNN, AdamW, LS | Cab Franc | 0.776 | 0.890 |
| six-head CNN, AdamW, LS | Chardonnay | 0.996 | 0.954 |
| six-head CNN, AdamW, LS | Vidal | 0.828 | 0.745 |
| six-head CNN, AdamW, MGDA | Baco | 0.831 | 0.916 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.884 | 0.747 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.924 | 0.868 |
| six-head CNN, AdamW, MGDA | Vidal | 0.580 | 0.687 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.806 | 0.957 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.840 | 0.695 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.992 | 0.721 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.524 | 0.916 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.839 | 0.812 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.784 | 0.848 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.984 | 0.715 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.608 | 0.910 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.968 | 0.866 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.732 | 0.943 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.972 | 0.953 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.832 | 0.765 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.867 | 0.947 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.708 | 0.678 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.964 | 0.798 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.584 | 0.702 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.815 | 0.732 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.756 | 0.818 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.960 | 0.661 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.456 | 0.891 |
| six-head CNN, AdamW, UPGrad | Baco | 0.976 | 1.000 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.796 | 0.768 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.996 | 0.922 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.744 | 0.819 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 213 | 0 | 7 | 28 |
| six-head CNN, AdamW, LS | Cab Franc | 10 | 194 | 4 | 42 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, LS | Vidal | 18 | 24 | 1 | 207 |
| six-head CNN, AdamW, MGDA | Baco | 206 | 0 | 17 | 25 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0 | 221 | 6 | 23 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 1 | 231 | 18 |
| six-head CNN, AdamW, MGDA | Vidal | 19 | 74 | 12 | 145 |
| six-head CNN, AdamW, MGDA-GN | Baco | 200 | 9 | 37 | 2 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 3 | 210 | 28 | 9 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 1 | 248 | 1 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 6 | 82 | 31 | 131 |
| six-head CNN, AdamW, MGDA-LN | Baco | 208 | 0 | 37 | 3 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 10 | 196 | 34 | 10 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 2 | 246 | 2 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 38 | 33 | 27 | 152 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 240 | 1 | 1 | 6 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 9 | 183 | 5 | 53 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 1 | 1 | 243 | 5 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 27 | 9 | 6 | 208 |
| six-head CNN, AdamW, SVD-PGA | Baco | 215 | 0 | 17 | 16 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 2 | 177 | 33 | 38 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 1 | 241 | 8 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 10 | 83 | 11 | 146 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 202 | 0 | 42 | 4 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 36 | 189 | 17 | 8 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 1 | 7 | 240 | 2 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 37 | 35 | 64 | 114 |
| six-head CNN, AdamW, UPGrad | Baco | 242 | 0 | 4 | 2 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 199 | 13 | 38 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, UPGrad | Vidal | 0 | 60 | 4 | 186 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.560 [0.545, 0.576] | 0.792 [0.765, 0.824] | 0.440 [0.422, 0.458] | 0.423 [0.411, 0.435] | 0.551 [0.535, 0.569] |
| six-head CNN, AdamW, MGDA | 0.504 [0.491, 0.517] | 0.671 [0.647, 0.690] | 0.418 [0.402, 0.434] | 0.373 [0.363, 0.383] | 0.480 [0.466, 0.492] |
| six-head CNN, AdamW, MGDA-GN | 0.576 [0.561, 0.591] | 0.659 [0.635, 0.682] | 0.533 [0.515, 0.552] | 0.422 [0.409, 0.435] | 0.515 [0.499, 0.529] |
| six-head CNN, AdamW, MGDA-LN | 0.626 [0.608, 0.642] | 0.682 [0.651, 0.714] | 0.596 [0.578, 0.615] | 0.466 [0.450, 0.482] | 0.554 [0.533, 0.574] |
| six-head CNN, AdamW, MGDA-LGN | 0.547 [0.531, 0.564] | 0.671 [0.647, 0.694] | 0.483 [0.460, 0.505] | 0.401 [0.388, 0.415] | 0.502 [0.486, 0.518] |
| six-head CNN, AdamW, SVD-PGA | 0.592 [0.580, 0.604] | 0.682 [0.667, 0.698] | 0.546 [0.529, 0.562] | 0.437 [0.426, 0.448] | 0.533 [0.522, 0.543] |
| six-head CNN, AdamW, OSNMF-PGA | 0.647 [0.632, 0.662] | 0.725 [0.694, 0.753] | 0.606 [0.590, 0.623] | 0.488 [0.474, 0.503] | 0.584 [0.565, 0.602] |
| six-head CNN, AdamW, UPGrad | 0.603 [0.591, 0.616] | 0.678 [0.663, 0.694] | 0.564 [0.546, 0.582] | 0.446 [0.435, 0.458] | 0.538 [0.527, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 202 | 53 | 276 | 217 |
| six-head CNN, AdamW, MGDA | 171 | 84 | 287 | 206 |
| six-head CNN, AdamW, MGDA-GN | 168 | 87 | 230 | 263 |
| six-head CNN, AdamW, MGDA-LN | 174 | 81 | 199 | 294 |
| six-head CNN, AdamW, MGDA-LGN | 171 | 84 | 255 | 238 |
| six-head CNN, AdamW, SVD-PGA | 174 | 81 | 224 | 269 |
| six-head CNN, AdamW, OSNMF-PGA | 185 | 70 | 194 | 299 |
| six-head CNN, AdamW, UPGrad | 173 | 82 | 215 | 278 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.620 [0.606, 0.636] | 0.789 [0.758, 0.820] | 0.562 [0.546, 0.580] | 0.383 [0.370, 0.397] | 0.516 [0.499, 0.534] |
| six-head CNN, AdamW, MGDA | 0.574 [0.561, 0.585] | 0.668 [0.645, 0.688] | 0.542 [0.527, 0.555] | 0.335 [0.324, 0.344] | 0.446 [0.432, 0.458] |
| six-head CNN, AdamW, MGDA-GN | 0.613 [0.599, 0.626] | 0.656 [0.633, 0.680] | 0.598 [0.582, 0.615] | 0.361 [0.348, 0.373] | 0.465 [0.450, 0.480] |
| six-head CNN, AdamW, MGDA-LN | 0.716 [0.704, 0.728] | 0.680 [0.648, 0.711] | 0.729 [0.716, 0.741] | 0.464 [0.448, 0.480] | 0.552 [0.532, 0.571] |
| six-head CNN, AdamW, MGDA-LGN | 0.648 [0.634, 0.662] | 0.668 [0.645, 0.691] | 0.642 [0.625, 0.658] | 0.391 [0.378, 0.406] | 0.494 [0.478, 0.509] |
| six-head CNN, AdamW, SVD-PGA | 0.691 [0.682, 0.700] | 0.680 [0.664, 0.695] | 0.695 [0.685, 0.708] | 0.435 [0.424, 0.446] | 0.530 [0.519, 0.541] |
| six-head CNN, AdamW, OSNMF-PGA | 0.726 [0.714, 0.738] | 0.723 [0.691, 0.750] | 0.728 [0.716, 0.741] | 0.478 [0.463, 0.494] | 0.575 [0.557, 0.594] |
| six-head CNN, AdamW, UPGrad | 0.657 [0.646, 0.668] | 0.676 [0.660, 0.691] | 0.651 [0.637, 0.666] | 0.400 [0.389, 0.412] | 0.503 [0.491, 0.515] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 202 | 54 | 325 | 417 |
| six-head CNN, AdamW, MGDA | 171 | 85 | 340 | 402 |
| six-head CNN, AdamW, MGDA-GN | 168 | 88 | 298 | 444 |
| six-head CNN, AdamW, MGDA-LN | 174 | 82 | 201 | 541 |
| six-head CNN, AdamW, MGDA-LGN | 171 | 85 | 266 | 476 |
| six-head CNN, AdamW, SVD-PGA | 174 | 82 | 226 | 516 |
| six-head CNN, AdamW, OSNMF-PGA | 185 | 71 | 202 | 540 |
| six-head CNN, AdamW, UPGrad | 173 | 83 | 259 | 483 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.664 [0.649, 0.678] | 0.639 [0.620, 0.655] | 0.709 [0.687, 0.734] | 0.795 [0.781, 0.809] | 0.708 [0.694, 0.722] |
| six-head CNN, AdamW, MGDA | 0.659 [0.645, 0.672] | 0.619 [0.600, 0.636] | 0.731 [0.712, 0.751] | 0.802 [0.791, 0.815] | 0.699 [0.684, 0.712] |
| six-head CNN, AdamW, MGDA-GN | 0.667 [0.650, 0.683] | 0.623 [0.603, 0.644] | 0.745 [0.720, 0.773] | 0.812 [0.795, 0.830] | 0.705 [0.688, 0.721] |
| six-head CNN, AdamW, MGDA-LN | 0.685 [0.674, 0.696] | 0.634 [0.619, 0.650] | 0.776 [0.762, 0.789] | 0.833 [0.824, 0.842] | 0.720 [0.709, 0.732] |
| six-head CNN, AdamW, MGDA-LGN | 0.690 [0.676, 0.703] | 0.677 [0.661, 0.692] | 0.715 [0.687, 0.742] | 0.807 [0.792, 0.823] | 0.736 [0.724, 0.749] |
| six-head CNN, AdamW, SVD-PGA | 0.638 [0.624, 0.652] | 0.537 [0.520, 0.554] | 0.817 [0.798, 0.837] | 0.838 [0.822, 0.854] | 0.655 [0.640, 0.670] |
| six-head CNN, AdamW, OSNMF-PGA | 0.696 [0.680, 0.712] | 0.739 [0.722, 0.758] | 0.620 [0.590, 0.651] | 0.775 [0.760, 0.790] | 0.757 [0.743, 0.770] |
| six-head CNN, AdamW, UPGrad | 0.687 [0.673, 0.700] | 0.694 [0.677, 0.710] | 0.676 [0.651, 0.701] | 0.791 [0.777, 0.804] | 0.739 [0.726, 0.751] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 407 | 230 | 105 | 256 |
| six-head CNN, AdamW, MGDA | 394 | 243 | 97 | 264 |
| six-head CNN, AdamW, MGDA-GN | 397 | 240 | 92 | 269 |
| six-head CNN, AdamW, MGDA-LN | 404 | 233 | 81 | 280 |
| six-head CNN, AdamW, MGDA-LGN | 431 | 206 | 103 | 258 |
| six-head CNN, AdamW, SVD-PGA | 342 | 295 | 66 | 295 |
| six-head CNN, AdamW, OSNMF-PGA | 471 | 166 | 137 | 224 |
| six-head CNN, AdamW, UPGrad | 442 | 195 | 117 | 244 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.571 [0.555, 0.588] | 0.434 [0.412, 0.460] | 0.724 [0.702, 0.750] | 0.639 [0.616, 0.664] | 0.517 [0.496, 0.540] |
| six-head CNN, AdamW, MGDA | 0.567 [0.551, 0.586] | 0.404 [0.376, 0.432] | 0.750 [0.730, 0.770] | 0.645 [0.622, 0.671] | 0.497 [0.472, 0.523] |
| six-head CNN, AdamW, MGDA-GN | 0.570 [0.548, 0.591] | 0.396 [0.364, 0.429] | 0.764 [0.736, 0.793] | 0.654 [0.621, 0.687] | 0.494 [0.462, 0.524] |
| six-head CNN, AdamW, MGDA-LN | 0.595 [0.582, 0.610] | 0.417 [0.394, 0.442] | 0.795 [0.781, 0.810] | 0.696 [0.676, 0.714] | 0.521 [0.499, 0.544] |
| six-head CNN, AdamW, MGDA-LGN | 0.600 [0.583, 0.619] | 0.482 [0.460, 0.505] | 0.733 [0.705, 0.761] | 0.670 [0.646, 0.697] | 0.561 [0.539, 0.583] |
| six-head CNN, AdamW, SVD-PGA | 0.537 [0.521, 0.555] | 0.273 [0.247, 0.301] | 0.835 [0.815, 0.855] | 0.651 [0.615, 0.687] | 0.384 [0.355, 0.415] |
| six-head CNN, AdamW, OSNMF-PGA | 0.612 [0.591, 0.632] | 0.593 [0.566, 0.621] | 0.634 [0.602, 0.665] | 0.646 [0.624, 0.668] | 0.618 [0.597, 0.640] |
| six-head CNN, AdamW, UPGrad | 0.595 [0.576, 0.612] | 0.508 [0.480, 0.535] | 0.693 [0.668, 0.719] | 0.650 [0.628, 0.672] | 0.570 [0.546, 0.593] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 172 | 224 | 97 | 255 |
| six-head CNN, AdamW, MGDA | 160 | 236 | 88 | 264 |
| six-head CNN, AdamW, MGDA-GN | 157 | 239 | 83 | 269 |
| six-head CNN, AdamW, MGDA-LN | 165 | 231 | 72 | 280 |
| six-head CNN, AdamW, MGDA-LGN | 191 | 205 | 94 | 258 |
| six-head CNN, AdamW, SVD-PGA | 108 | 288 | 58 | 294 |
| six-head CNN, AdamW, OSNMF-PGA | 235 | 161 | 129 | 223 |
| six-head CNN, AdamW, UPGrad | 201 | 195 | 108 | 244 |
