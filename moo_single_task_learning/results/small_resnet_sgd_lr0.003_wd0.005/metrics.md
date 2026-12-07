# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.894 [0.879, 0.908] |
| six-head small ResNet, SGD, MGDA | 0.883 [0.870, 0.897] |
| six-head small ResNet, SGD, MGDA-LN | 0.861 [0.846, 0.877] |
| six-head small ResNet, SGD, MGDA-LGN | 0.890 [0.875, 0.905] |
| six-head small ResNet, SGD, SVD-PGA | 0.885 [0.868, 0.902] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.895 [0.879, 0.910] |
| six-head small ResNet, SGD, UPGrad | 0.898 [0.886, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.968 | 0.956 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.848 | 0.858 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.960 | 0.960 |
| six-head small ResNet, SGD, LS | Vidal | 0.800 | 0.800 |
| six-head small ResNet, SGD, MGDA | Baco | 1.000 | 0.965 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.772 | 0.808 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.992 | 0.961 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.768 | 0.787 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.980 | 0.976 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.780 | 0.837 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.872 | 0.969 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.812 | 0.698 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.992 | 0.939 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.780 | 0.890 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.944 | 0.959 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.844 | 0.779 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.948 | 0.955 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.848 | 0.851 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.936 | 0.975 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.808 | 0.768 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.968 | 0.964 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.860 | 0.830 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.960 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.800 | 0.826 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.976 | 0.968 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.860 | 0.840 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.952 | 0.992 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.804 | 0.798 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 240 | 0 | 3 | 5 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 212 | 2 | 36 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, LS | Vidal | 11 | 34 | 5 | 200 |
| six-head small ResNet, SGD, MGDA | Baco | 248 | 0 | 0 | 0 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 1 | 193 | 6 | 50 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 0 | 248 | 2 |
| six-head small ResNet, SGD, MGDA | Vidal | 8 | 46 | 4 | 192 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 243 | 0 | 2 | 3 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 195 | 1 | 54 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 1 | 218 | 31 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 6 | 37 | 4 | 203 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 246 | 0 | 1 | 1 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 195 | 8 | 47 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 2 | 236 | 12 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 16 | 22 | 1 | 211 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 235 | 0 | 0 | 13 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 212 | 3 | 35 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 3 | 234 | 13 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 11 | 34 | 3 | 202 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 240 | 1 | 6 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 215 | 3 | 32 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 3 | 238 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 9 | 40 | 1 | 200 |
| six-head small ResNet, SGD, UPGrad | Baco | 242 | 0 | 0 | 6 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 215 | 2 | 33 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 238 | 12 |
| six-head small ResNet, SGD, UPGrad | Vidal | 8 | 41 | 0 | 201 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.608 [0.590, 0.626] | 0.745 [0.710, 0.777] | 0.538 [0.517, 0.558] | 0.455 [0.438, 0.470] | 0.565 [0.544, 0.584] |
| six-head small ResNet, SGD, MGDA | 0.672 [0.660, 0.683] | 0.592 [0.573, 0.612] | 0.714 [0.700, 0.726] | 0.517 [0.502, 0.531] | 0.552 [0.536, 0.566] |
| six-head small ResNet, SGD, MGDA-LN | 0.600 [0.580, 0.620] | 0.647 [0.612, 0.682] | 0.576 [0.552, 0.600] | 0.441 [0.421, 0.461] | 0.525 [0.501, 0.547] |
| six-head small ResNet, SGD, MGDA-LGN | 0.602 [0.584, 0.618] | 0.776 [0.745, 0.808] | 0.511 [0.491, 0.531] | 0.451 [0.436, 0.465] | 0.571 [0.551, 0.589] |
| six-head small ResNet, SGD, SVD-PGA | 0.555 [0.536, 0.572] | 0.812 [0.780, 0.843] | 0.422 [0.400, 0.444] | 0.421 [0.407, 0.434] | 0.554 [0.537, 0.571] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.584 [0.564, 0.603] | 0.812 [0.776, 0.847] | 0.467 [0.444, 0.489] | 0.440 [0.425, 0.455] | 0.571 [0.550, 0.590] |
| six-head small ResNet, SGD, UPGrad | 0.595 [0.579, 0.611] | 0.780 [0.749, 0.812] | 0.499 [0.481, 0.519] | 0.446 [0.433, 0.460] | 0.568 [0.550, 0.585] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 190 | 65 | 228 | 265 |
| six-head small ResNet, SGD, MGDA | 151 | 104 | 141 | 352 |
| six-head small ResNet, SGD, MGDA-LN | 165 | 90 | 209 | 284 |
| six-head small ResNet, SGD, MGDA-LGN | 198 | 57 | 241 | 252 |
| six-head small ResNet, SGD, SVD-PGA | 207 | 48 | 285 | 208 |
| six-head small ResNet, SGD, OSNMF-PGA | 207 | 48 | 263 | 230 |
| six-head small ResNet, SGD, UPGrad | 199 | 56 | 247 | 246 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.658 [0.643, 0.673] | 0.742 [0.707, 0.777] | 0.629 [0.613, 0.646] | 0.409 [0.393, 0.424] | 0.527 [0.507, 0.547] |
| six-head small ResNet, SGD, MGDA | 0.732 [0.721, 0.743] | 0.590 [0.570, 0.609] | 0.782 [0.768, 0.794] | 0.482 [0.466, 0.500] | 0.531 [0.515, 0.546] |
| six-head small ResNet, SGD, MGDA-LN | 0.659 [0.640, 0.676] | 0.645 [0.609, 0.680] | 0.664 [0.643, 0.685] | 0.399 [0.378, 0.418] | 0.493 [0.469, 0.516] |
| six-head small ResNet, SGD, MGDA-LGN | 0.655 [0.640, 0.671] | 0.773 [0.742, 0.805] | 0.615 [0.597, 0.632] | 0.409 [0.395, 0.424] | 0.535 [0.516, 0.554] |
| six-head small ResNet, SGD, SVD-PGA | 0.612 [0.598, 0.626] | 0.809 [0.777, 0.840] | 0.544 [0.530, 0.559] | 0.380 [0.368, 0.392] | 0.517 [0.500, 0.533] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.677 [0.661, 0.692] | 0.809 [0.773, 0.844] | 0.632 [0.616, 0.650] | 0.431 [0.415, 0.447] | 0.562 [0.542, 0.582] |
| six-head small ResNet, SGD, UPGrad | 0.693 [0.680, 0.706] | 0.777 [0.746, 0.809] | 0.664 [0.651, 0.678] | 0.444 [0.431, 0.458] | 0.565 [0.548, 0.583] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 190 | 66 | 275 | 467 |
| six-head small ResNet, SGD, MGDA | 151 | 105 | 162 | 580 |
| six-head small ResNet, SGD, MGDA-LN | 165 | 91 | 249 | 493 |
| six-head small ResNet, SGD, MGDA-LGN | 198 | 58 | 286 | 456 |
| six-head small ResNet, SGD, SVD-PGA | 207 | 49 | 338 | 404 |
| six-head small ResNet, SGD, OSNMF-PGA | 207 | 49 | 273 | 469 |
| six-head small ResNet, SGD, UPGrad | 199 | 57 | 249 | 493 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.681 [0.667, 0.695] | 0.631 [0.612, 0.650] | 0.770 [0.748, 0.792] | 0.829 [0.814, 0.842] | 0.717 [0.703, 0.730] |
| six-head small ResNet, SGD, MGDA | 0.673 [0.660, 0.685] | 0.612 [0.597, 0.628] | 0.781 [0.759, 0.801] | 0.832 [0.817, 0.845] | 0.705 [0.692, 0.717] |
| six-head small ResNet, SGD, MGDA-LN | 0.673 [0.660, 0.685] | 0.689 [0.675, 0.703] | 0.645 [0.623, 0.668] | 0.774 [0.762, 0.786] | 0.729 [0.718, 0.740] |
| six-head small ResNet, SGD, MGDA-LGN | 0.666 [0.650, 0.682] | 0.603 [0.582, 0.625] | 0.778 [0.756, 0.801] | 0.828 [0.813, 0.843] | 0.698 [0.681, 0.714] |
| six-head small ResNet, SGD, SVD-PGA | 0.695 [0.680, 0.710] | 0.691 [0.672, 0.710] | 0.704 [0.679, 0.729] | 0.804 [0.791, 0.818] | 0.743 [0.729, 0.756] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.691 [0.681, 0.701] | 0.658 [0.645, 0.672] | 0.751 [0.734, 0.767] | 0.823 [0.813, 0.833] | 0.731 [0.721, 0.741] |
| six-head small ResNet, SGD, UPGrad | 0.680 [0.667, 0.693] | 0.642 [0.625, 0.658] | 0.748 [0.729, 0.767] | 0.818 [0.805, 0.831] | 0.719 [0.706, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 402 | 235 | 83 | 278 |
| six-head small ResNet, SGD, MGDA | 390 | 247 | 79 | 282 |
| six-head small ResNet, SGD, MGDA-LN | 439 | 198 | 128 | 233 |
| six-head small ResNet, SGD, MGDA-LGN | 384 | 253 | 80 | 281 |
| six-head small ResNet, SGD, SVD-PGA | 440 | 197 | 107 | 254 |
| six-head small ResNet, SGD, OSNMF-PGA | 419 | 218 | 90 | 271 |
| six-head small ResNet, SGD, UPGrad | 409 | 228 | 91 | 270 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.591 [0.574, 0.608] | 0.414 [0.386, 0.442] | 0.790 [0.767, 0.812] | 0.689 [0.661, 0.715] | 0.517 [0.491, 0.544] |
| six-head small ResNet, SGD, MGDA | 0.582 [0.566, 0.596] | 0.386 [0.364, 0.409] | 0.801 [0.781, 0.821] | 0.686 [0.659, 0.711] | 0.494 [0.471, 0.517] |
| six-head small ResNet, SGD, MGDA-LN | 0.578 [0.560, 0.595] | 0.503 [0.477, 0.528] | 0.662 [0.639, 0.685] | 0.626 [0.606, 0.645] | 0.557 [0.536, 0.578] |
| six-head small ResNet, SGD, MGDA-LGN | 0.582 [0.563, 0.600] | 0.394 [0.366, 0.424] | 0.793 [0.770, 0.815] | 0.681 [0.652, 0.708] | 0.499 [0.471, 0.527] |
| six-head small ResNet, SGD, SVD-PGA | 0.611 [0.592, 0.631] | 0.513 [0.485, 0.540] | 0.722 [0.696, 0.744] | 0.674 [0.652, 0.698] | 0.582 [0.557, 0.607] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.603 [0.590, 0.616] | 0.455 [0.434, 0.475] | 0.770 [0.753, 0.784] | 0.690 [0.672, 0.706] | 0.548 [0.529, 0.567] |
| six-head small ResNet, SGD, UPGrad | 0.587 [0.571, 0.603] | 0.427 [0.402, 0.452] | 0.767 [0.747, 0.787] | 0.673 [0.650, 0.696] | 0.522 [0.498, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 164 | 232 | 74 | 278 |
| six-head small ResNet, SGD, MGDA | 153 | 243 | 70 | 282 |
| six-head small ResNet, SGD, MGDA-LN | 199 | 197 | 119 | 233 |
| six-head small ResNet, SGD, MGDA-LGN | 156 | 240 | 73 | 279 |
| six-head small ResNet, SGD, SVD-PGA | 203 | 193 | 98 | 254 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 216 | 81 | 271 |
| six-head small ResNet, SGD, UPGrad | 169 | 227 | 82 | 270 |
