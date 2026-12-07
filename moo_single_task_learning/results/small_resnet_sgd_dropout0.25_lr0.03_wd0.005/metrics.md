# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.889 [0.873, 0.903] |
| six-head small ResNet, SGD, MGDA | 0.857 [0.840, 0.873] |
| six-head small ResNet, SGD, MGDA-LN | 0.844 [0.827, 0.860] |
| six-head small ResNet, SGD, MGDA-LGN | 0.841 [0.823, 0.859] |
| six-head small ResNet, SGD, SVD-PGA | 0.889 [0.872, 0.906] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.888 [0.871, 0.904] |
| six-head small ResNet, SGD, UPGrad | 0.851 [0.835, 0.867] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.923 | 0.950 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.860 | 0.860 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.952 | 0.979 |
| six-head small ResNet, SGD, LS | Vidal | 0.820 | 0.777 |
| six-head small ResNet, SGD, MGDA | Baco | 0.923 | 0.979 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.820 | 0.762 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.908 | 0.970 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.776 | 0.743 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.968 | 0.913 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.728 | 0.802 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.956 | 0.937 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.724 | 0.715 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.907 | 0.915 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.768 | 0.807 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.964 | 0.849 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.724 | 0.787 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.843 | 0.968 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.904 | 0.846 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.956 | 0.968 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.852 | 0.795 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.956 | 0.871 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.824 | 0.869 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.932 | 0.955 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.840 | 0.857 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.907 | 0.938 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.852 | 0.766 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.912 | 0.908 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.732 | 0.799 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 229 | 0 | 3 | 16 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 215 | 0 | 35 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 4 | 238 | 8 |
| six-head small ResNet, SGD, LS | Vidal | 12 | 31 | 2 | 205 |
| six-head small ResNet, SGD, MGDA | Baco | 229 | 0 | 0 | 19 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 205 | 2 | 43 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 18 | 227 | 5 |
| six-head small ResNet, SGD, MGDA | Vidal | 5 | 46 | 5 | 194 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 240 | 0 | 0 | 8 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 1 | 182 | 13 | 54 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 1 | 239 | 10 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 22 | 44 | 3 | 181 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 225 | 1 | 2 | 20 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 6 | 192 | 28 | 24 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 4 | 241 | 5 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 15 | 41 | 13 | 181 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 209 | 7 | 1 | 31 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 1 | 226 | 3 | 20 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 2 | 5 | 239 | 4 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 4 | 29 | 4 | 213 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 237 | 0 | 5 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 17 | 206 | 1 | 26 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 10 | 4 | 233 | 3 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 27 | 5 | 210 |
| six-head small ResNet, SGD, UPGrad | Baco | 225 | 0 | 9 | 14 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 1 | 213 | 9 | 27 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 17 | 228 | 5 |
| six-head small ResNet, SGD, UPGrad | Vidal | 14 | 48 | 5 | 183 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.611 [0.594, 0.627] | 0.733 [0.698, 0.765] | 0.548 [0.527, 0.568] | 0.456 [0.441, 0.471] | 0.562 [0.542, 0.582] |
| six-head small ResNet, SGD, MGDA | 0.578 [0.561, 0.594] | 0.710 [0.682, 0.737] | 0.509 [0.491, 0.527] | 0.428 [0.414, 0.442] | 0.534 [0.518, 0.551] |
| six-head small ResNet, SGD, MGDA-LN | 0.648 [0.632, 0.664] | 0.671 [0.639, 0.706] | 0.637 [0.619, 0.655] | 0.489 [0.471, 0.506] | 0.565 [0.543, 0.587] |
| six-head small ResNet, SGD, MGDA-LGN | 0.615 [0.598, 0.632] | 0.753 [0.718, 0.788] | 0.544 [0.523, 0.564] | 0.460 [0.445, 0.476] | 0.571 [0.551, 0.591] |
| six-head small ResNet, SGD, SVD-PGA | 0.622 [0.608, 0.635] | 0.557 [0.533, 0.580] | 0.655 [0.639, 0.671] | 0.455 [0.438, 0.472] | 0.501 [0.482, 0.519] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.627 [0.608, 0.647] | 0.761 [0.725, 0.796] | 0.558 [0.535, 0.582] | 0.471 [0.454, 0.489] | 0.582 [0.561, 0.603] |
| six-head small ResNet, SGD, UPGrad | 0.624 [0.612, 0.635] | 0.631 [0.612, 0.647] | 0.621 [0.604, 0.637] | 0.463 [0.450, 0.474] | 0.534 [0.519, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 187 | 68 | 223 | 270 |
| six-head small ResNet, SGD, MGDA | 181 | 74 | 242 | 251 |
| six-head small ResNet, SGD, MGDA-LN | 171 | 84 | 179 | 314 |
| six-head small ResNet, SGD, MGDA-LGN | 192 | 63 | 225 | 268 |
| six-head small ResNet, SGD, SVD-PGA | 142 | 113 | 170 | 323 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 61 | 218 | 275 |
| six-head small ResNet, SGD, UPGrad | 161 | 94 | 187 | 306 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.666 [0.649, 0.682] | 0.734 [0.699, 0.766] | 0.643 [0.624, 0.662] | 0.415 [0.398, 0.432] | 0.530 [0.510, 0.550] |
| six-head small ResNet, SGD, MGDA | 0.655 [0.641, 0.669] | 0.707 [0.680, 0.734] | 0.637 [0.620, 0.654] | 0.402 [0.388, 0.417] | 0.513 [0.495, 0.531] |
| six-head small ResNet, SGD, MGDA-LN | 0.704 [0.689, 0.719] | 0.668 [0.633, 0.703] | 0.717 [0.701, 0.733] | 0.449 [0.429, 0.468] | 0.537 [0.514, 0.559] |
| six-head small ResNet, SGD, MGDA-LGN | 0.683 [0.668, 0.698] | 0.750 [0.715, 0.781] | 0.660 [0.643, 0.677] | 0.432 [0.416, 0.448] | 0.549 [0.528, 0.568] |
| six-head small ResNet, SGD, SVD-PGA | 0.624 [0.609, 0.638] | 0.555 [0.527, 0.578] | 0.648 [0.631, 0.666] | 0.352 [0.336, 0.368] | 0.431 [0.412, 0.449] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.646 [0.627, 0.665] | 0.758 [0.719, 0.793] | 0.608 [0.586, 0.628] | 0.400 [0.382, 0.418] | 0.524 [0.501, 0.545] |
| six-head small ResNet, SGD, UPGrad | 0.695 [0.683, 0.707] | 0.629 [0.609, 0.645] | 0.718 [0.704, 0.732] | 0.435 [0.420, 0.450] | 0.514 [0.499, 0.528] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 188 | 68 | 265 | 477 |
| six-head small ResNet, SGD, MGDA | 181 | 75 | 269 | 473 |
| six-head small ResNet, SGD, MGDA-LN | 171 | 85 | 210 | 532 |
| six-head small ResNet, SGD, MGDA-LGN | 192 | 64 | 252 | 490 |
| six-head small ResNet, SGD, SVD-PGA | 142 | 114 | 261 | 481 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 62 | 291 | 451 |
| six-head small ResNet, SGD, UPGrad | 161 | 95 | 209 | 533 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.651 [0.635, 0.665] | 0.628 [0.608, 0.647] | 0.693 [0.670, 0.715] | 0.783 [0.769, 0.796] | 0.697 [0.681, 0.711] |
| six-head small ResNet, SGD, MGDA | 0.671 [0.657, 0.685] | 0.642 [0.623, 0.661] | 0.723 [0.701, 0.745] | 0.804 [0.790, 0.817] | 0.714 [0.700, 0.728] |
| six-head small ResNet, SGD, MGDA-LN | 0.679 [0.666, 0.692] | 0.673 [0.655, 0.689] | 0.690 [0.670, 0.709] | 0.793 [0.781, 0.805] | 0.728 [0.715, 0.741] |
| six-head small ResNet, SGD, MGDA-LGN | 0.678 [0.664, 0.691] | 0.736 [0.719, 0.752] | 0.576 [0.551, 0.598] | 0.754 [0.742, 0.765] | 0.745 [0.733, 0.757] |
| six-head small ResNet, SGD, SVD-PGA | 0.686 [0.670, 0.701] | 0.699 [0.680, 0.716] | 0.665 [0.634, 0.695] | 0.786 [0.771, 0.801] | 0.740 [0.726, 0.753] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.629 [0.615, 0.643] | 0.521 [0.502, 0.540] | 0.820 [0.803, 0.837] | 0.836 [0.822, 0.851] | 0.642 [0.626, 0.658] |
| six-head small ResNet, SGD, UPGrad | 0.654 [0.638, 0.669] | 0.592 [0.573, 0.611] | 0.765 [0.740, 0.789] | 0.816 [0.799, 0.833] | 0.686 [0.671, 0.701] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 400 | 237 | 111 | 250 |
| six-head small ResNet, SGD, MGDA | 409 | 228 | 100 | 261 |
| six-head small ResNet, SGD, MGDA-LN | 429 | 208 | 112 | 249 |
| six-head small ResNet, SGD, MGDA-LGN | 469 | 168 | 153 | 208 |
| six-head small ResNet, SGD, SVD-PGA | 445 | 192 | 121 | 240 |
| six-head small ResNet, SGD, OSNMF-PGA | 332 | 305 | 65 | 296 |
| six-head small ResNet, SGD, UPGrad | 377 | 260 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.566 [0.547, 0.583] | 0.439 [0.414, 0.465] | 0.707 [0.685, 0.730] | 0.628 [0.605, 0.650] | 0.517 [0.493, 0.540] |
| six-head small ResNet, SGD, MGDA | 0.575 [0.556, 0.594] | 0.429 [0.402, 0.457] | 0.739 [0.716, 0.761] | 0.649 [0.624, 0.674] | 0.517 [0.492, 0.542] |
| six-head small ResNet, SGD, MGDA-LN | 0.603 [0.588, 0.618] | 0.513 [0.492, 0.535] | 0.705 [0.682, 0.727] | 0.661 [0.644, 0.680] | 0.578 [0.560, 0.595] |
| six-head small ResNet, SGD, MGDA-LGN | 0.587 [0.570, 0.604] | 0.586 [0.561, 0.611] | 0.588 [0.562, 0.611] | 0.615 [0.598, 0.632] | 0.600 [0.581, 0.619] |
| six-head small ResNet, SGD, SVD-PGA | 0.596 [0.575, 0.616] | 0.520 [0.492, 0.548] | 0.682 [0.651, 0.710] | 0.648 [0.623, 0.672] | 0.577 [0.553, 0.601] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.543 [0.528, 0.557] | 0.280 [0.258, 0.303] | 0.838 [0.818, 0.855] | 0.661 [0.629, 0.692] | 0.394 [0.366, 0.420] |
| six-head small ResNet, SGD, UPGrad | 0.553 [0.535, 0.572] | 0.351 [0.323, 0.379] | 0.781 [0.753, 0.807] | 0.644 [0.611, 0.676] | 0.454 [0.425, 0.483] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 174 | 222 | 103 | 249 |
| six-head small ResNet, SGD, MGDA | 170 | 226 | 92 | 260 |
| six-head small ResNet, SGD, MGDA-LN | 203 | 193 | 104 | 248 |
| six-head small ResNet, SGD, MGDA-LGN | 232 | 164 | 145 | 207 |
| six-head small ResNet, SGD, SVD-PGA | 206 | 190 | 112 | 240 |
| six-head small ResNet, SGD, OSNMF-PGA | 111 | 285 | 57 | 295 |
| six-head small ResNet, SGD, UPGrad | 139 | 257 | 77 | 275 |
