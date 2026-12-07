# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.912 [0.902, 0.923] |
| six-head small ResNet, SGD, MGDA | 0.889 [0.875, 0.903] |
| six-head small ResNet, SGD, MGDA-LN | 0.833 [0.818, 0.849] |
| six-head small ResNet, SGD, MGDA-LGN | 0.860 [0.846, 0.874] |
| six-head small ResNet, SGD, SVD-PGA | 0.817 [0.800, 0.834] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.833 [0.816, 0.850] |
| six-head small ResNet, SGD, UPGrad | 0.882 [0.869, 0.895] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.968 | 0.876 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.912 | 0.934 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.976 | 0.961 |
| six-head small ResNet, SGD, LS | Vidal | 0.792 | 0.876 |
| six-head small ResNet, SGD, MGDA | Baco | 0.960 | 0.930 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.876 | 0.842 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.980 | 0.953 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.740 | 0.822 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.887 | 0.917 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.784 | 0.781 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.872 | 0.890 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.788 | 0.752 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.948 | 0.992 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.780 | 0.799 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.908 | 0.966 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.804 | 0.713 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.883 | 0.965 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.796 | 0.706 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.920 | 0.947 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.668 | 0.679 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.883 | 0.995 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.876 | 0.691 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.900 | 0.987 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.672 | 0.721 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.992 | 0.992 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.868 | 0.819 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.876 | 0.978 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.792 | 0.759 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 240 | 0 | 4 | 4 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 228 | 4 | 18 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 0 | 244 | 6 |
| six-head small ResNet, SGD, LS | Vidal | 34 | 16 | 2 | 198 |
| six-head small ResNet, SGD, MGDA | Baco | 238 | 0 | 0 | 10 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 2 | 219 | 3 | 26 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 1 | 245 | 4 |
| six-head small ResNet, SGD, MGDA | Vidal | 16 | 40 | 9 | 185 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 220 | 0 | 7 | 21 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 196 | 14 | 40 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 28 | 218 | 4 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 20 | 27 | 6 | 197 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 235 | 0 | 4 | 9 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 2 | 195 | 4 | 49 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 227 | 23 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0 | 49 | 0 | 201 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 219 | 0 | 4 | 25 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 199 | 4 | 47 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 13 | 230 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 8 | 70 | 5 | 167 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 219 | 0 | 0 | 29 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 219 | 3 | 28 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 17 | 225 | 8 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 81 | 0 | 168 |
| six-head small ResNet, SGD, UPGrad | Baco | 246 | 0 | 1 | 1 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 217 | 2 | 31 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 219 | 31 |
| six-head small ResNet, SGD, UPGrad | Vidal | 2 | 48 | 2 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.548 [0.533, 0.561] | 0.757 [0.733, 0.780] | 0.440 [0.424, 0.456] | 0.412 [0.400, 0.422] | 0.533 [0.519, 0.547] |
| six-head small ResNet, SGD, MGDA | 0.619 [0.600, 0.636] | 0.471 [0.439, 0.502] | 0.696 [0.675, 0.716] | 0.444 [0.420, 0.467] | 0.457 [0.432, 0.482] |
| six-head small ResNet, SGD, MGDA-LN | 0.664 [0.651, 0.676] | 0.592 [0.573, 0.612] | 0.702 [0.686, 0.718] | 0.507 [0.490, 0.522] | 0.546 [0.530, 0.561] |
| six-head small ResNet, SGD, MGDA-LGN | 0.563 [0.543, 0.582] | 0.596 [0.561, 0.627] | 0.546 [0.521, 0.572] | 0.404 [0.385, 0.422] | 0.482 [0.459, 0.503] |
| six-head small ResNet, SGD, SVD-PGA | 0.587 [0.570, 0.606] | 0.737 [0.706, 0.769] | 0.509 [0.487, 0.531] | 0.437 [0.423, 0.453] | 0.549 [0.531, 0.568] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.578 [0.561, 0.595] | 0.706 [0.678, 0.733] | 0.511 [0.489, 0.533] | 0.428 [0.413, 0.442] | 0.533 [0.515, 0.550] |
| six-head small ResNet, SGD, UPGrad | 0.611 [0.596, 0.626] | 0.624 [0.596, 0.655] | 0.604 [0.588, 0.621] | 0.449 [0.434, 0.465] | 0.522 [0.503, 0.542] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 193 | 62 | 276 | 217 |
| six-head small ResNet, SGD, MGDA | 120 | 135 | 150 | 343 |
| six-head small ResNet, SGD, MGDA-LN | 151 | 104 | 147 | 346 |
| six-head small ResNet, SGD, MGDA-LGN | 152 | 103 | 224 | 269 |
| six-head small ResNet, SGD, SVD-PGA | 188 | 67 | 242 | 251 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 75 | 241 | 252 |
| six-head small ResNet, SGD, UPGrad | 159 | 96 | 195 | 298 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.559 [0.541, 0.576] | 0.758 [0.734, 0.781] | 0.491 [0.469, 0.512] | 0.339 [0.327, 0.351] | 0.469 [0.454, 0.483] |
| six-head small ResNet, SGD, MGDA | 0.664 [0.648, 0.680] | 0.469 [0.438, 0.496] | 0.732 [0.713, 0.751] | 0.376 [0.353, 0.399] | 0.417 [0.392, 0.440] |
| six-head small ResNet, SGD, MGDA-LN | 0.699 [0.684, 0.713] | 0.590 [0.570, 0.609] | 0.737 [0.720, 0.755] | 0.436 [0.418, 0.455] | 0.502 [0.484, 0.518] |
| six-head small ResNet, SGD, MGDA-LGN | 0.622 [0.603, 0.641] | 0.594 [0.559, 0.629] | 0.632 [0.609, 0.655] | 0.358 [0.338, 0.376] | 0.446 [0.423, 0.468] |
| six-head small ResNet, SGD, SVD-PGA | 0.682 [0.667, 0.696] | 0.734 [0.703, 0.766] | 0.664 [0.647, 0.681] | 0.430 [0.414, 0.446] | 0.543 [0.523, 0.562] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.677 [0.664, 0.691] | 0.703 [0.672, 0.734] | 0.668 [0.654, 0.683] | 0.423 [0.408, 0.438] | 0.528 [0.509, 0.547] |
| six-head small ResNet, SGD, UPGrad | 0.690 [0.677, 0.703] | 0.621 [0.594, 0.652] | 0.714 [0.701, 0.728] | 0.429 [0.412, 0.445] | 0.507 [0.487, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 194 | 62 | 378 | 364 |
| six-head small ResNet, SGD, MGDA | 120 | 136 | 199 | 543 |
| six-head small ResNet, SGD, MGDA-LN | 151 | 105 | 195 | 547 |
| six-head small ResNet, SGD, MGDA-LGN | 152 | 104 | 273 | 469 |
| six-head small ResNet, SGD, SVD-PGA | 188 | 68 | 249 | 493 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 76 | 246 | 496 |
| six-head small ResNet, SGD, UPGrad | 159 | 97 | 212 | 530 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.676 [0.664, 0.688] | 0.637 [0.623, 0.653] | 0.745 [0.723, 0.767] | 0.815 [0.802, 0.829] | 0.715 [0.704, 0.727] |
| six-head small ResNet, SGD, MGDA | 0.660 [0.649, 0.671] | 0.653 [0.639, 0.667] | 0.673 [0.657, 0.690] | 0.779 [0.770, 0.790] | 0.711 [0.700, 0.721] |
| six-head small ResNet, SGD, MGDA-LN | 0.660 [0.644, 0.677] | 0.612 [0.590, 0.633] | 0.745 [0.720, 0.773] | 0.809 [0.793, 0.826] | 0.697 [0.679, 0.714] |
| six-head small ResNet, SGD, MGDA-LGN | 0.661 [0.643, 0.678] | 0.662 [0.641, 0.684] | 0.659 [0.632, 0.684] | 0.774 [0.759, 0.789] | 0.714 [0.697, 0.730] |
| six-head small ResNet, SGD, SVD-PGA | 0.689 [0.674, 0.703] | 0.675 [0.658, 0.692] | 0.715 [0.690, 0.740] | 0.807 [0.793, 0.822] | 0.735 [0.721, 0.749] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.666 [0.653, 0.679] | 0.626 [0.609, 0.642] | 0.737 [0.715, 0.759] | 0.808 [0.794, 0.822] | 0.706 [0.692, 0.719] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.655, 0.680] | 0.619 [0.603, 0.634] | 0.756 [0.737, 0.776] | 0.817 [0.804, 0.830] | 0.704 [0.692, 0.717] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 406 | 231 | 92 | 269 |
| six-head small ResNet, SGD, MGDA | 416 | 221 | 118 | 243 |
| six-head small ResNet, SGD, MGDA-LN | 390 | 247 | 92 | 269 |
| six-head small ResNet, SGD, MGDA-LGN | 422 | 215 | 123 | 238 |
| six-head small ResNet, SGD, SVD-PGA | 430 | 207 | 103 | 258 |
| six-head small ResNet, SGD, OSNMF-PGA | 399 | 238 | 95 | 266 |
| six-head small ResNet, SGD, UPGrad | 394 | 243 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.582 [0.566, 0.598] | 0.419 [0.396, 0.444] | 0.764 [0.741, 0.784] | 0.667 [0.643, 0.691] | 0.515 [0.493, 0.537] |
| six-head small ResNet, SGD, MGDA | 0.563 [0.549, 0.576] | 0.449 [0.427, 0.470] | 0.690 [0.673, 0.707] | 0.620 [0.603, 0.637] | 0.521 [0.502, 0.539] |
| six-head small ResNet, SGD, MGDA-LN | 0.574 [0.552, 0.595] | 0.407 [0.374, 0.439] | 0.761 [0.736, 0.787] | 0.657 [0.624, 0.688] | 0.502 [0.471, 0.531] |
| six-head small ResNet, SGD, MGDA-LGN | 0.584 [0.565, 0.604] | 0.508 [0.477, 0.535] | 0.670 [0.645, 0.696] | 0.634 [0.611, 0.656] | 0.564 [0.539, 0.588] |
| six-head small ResNet, SGD, SVD-PGA | 0.602 [0.583, 0.622] | 0.485 [0.457, 0.513] | 0.733 [0.707, 0.759] | 0.671 [0.648, 0.697] | 0.563 [0.539, 0.589] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.571 [0.553, 0.587] | 0.409 [0.384, 0.434] | 0.753 [0.730, 0.776] | 0.651 [0.625, 0.675] | 0.502 [0.477, 0.526] |
| six-head small ResNet, SGD, UPGrad | 0.572 [0.556, 0.588] | 0.391 [0.366, 0.417] | 0.776 [0.756, 0.795] | 0.662 [0.638, 0.687] | 0.492 [0.468, 0.516] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 166 | 230 | 83 | 269 |
| six-head small ResNet, SGD, MGDA | 178 | 218 | 109 | 243 |
| six-head small ResNet, SGD, MGDA-LN | 161 | 235 | 84 | 268 |
| six-head small ResNet, SGD, MGDA-LGN | 201 | 195 | 116 | 236 |
| six-head small ResNet, SGD, SVD-PGA | 192 | 204 | 94 | 258 |
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 234 | 87 | 265 |
| six-head small ResNet, SGD, UPGrad | 155 | 241 | 79 | 273 |
