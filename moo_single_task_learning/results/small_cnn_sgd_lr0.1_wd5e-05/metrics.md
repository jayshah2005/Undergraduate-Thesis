# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.445 [0.430, 0.461] |
| six-head CNN, SGD, MGDA | 0.829 [0.811, 0.846] |
| six-head CNN, SGD, MGDA-GN | 0.800 [0.784, 0.815] |
| six-head CNN, SGD, MGDA-LN | 0.848 [0.832, 0.863] |
| six-head CNN, SGD, MGDA-LGN | 0.806 [0.789, 0.822] |
| six-head CNN, SGD, SVD-PGA | 0.763 [0.747, 0.777] |
| six-head CNN, SGD, OSNMF-PGA | 0.818 [0.803, 0.834] |
| six-head CNN, SGD, UPGrad | 0.866 [0.852, 0.880] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.802 | 0.369 |
| six-head CNN, SGD, LS | Cab Franc | 0.616 | 0.586 |
| six-head CNN, SGD, LS | Chardonnay | 0.252 | 0.940 |
| six-head CNN, SGD, LS | Vidal | 0.112 | 0.217 |
| six-head CNN, SGD, MGDA | Baco | 0.907 | 0.904 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.688 | 0.835 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.976 | 0.914 |
| six-head CNN, SGD, MGDA | Vidal | 0.744 | 0.674 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.843 | 0.755 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.652 | 0.964 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.960 | 0.909 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.744 | 0.646 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.976 | 0.849 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.740 | 0.954 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.980 | 0.814 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.696 | 0.798 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.839 | 0.812 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.644 | 0.885 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.980 | 0.822 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.760 | 0.725 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.831 | 0.967 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.816 | 0.630 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.960 | 0.789 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.444 | 0.707 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.923 | 0.970 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.920 | 0.671 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.860 | 0.853 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.568 | 0.850 |
| six-head CNN, SGD, UPGrad | Baco | 0.931 | 0.856 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.760 | 0.927 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.976 | 0.921 |
| six-head CNN, SGD, UPGrad | Vidal | 0.796 | 0.771 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 199 | 3 | 0 | 46 |
| six-head CNN, SGD, LS | Cab Franc | 66 | 154 | 4 | 26 |
| six-head CNN, SGD, LS | Chardonnay | 91 | 67 | 63 | 29 |
| six-head CNN, SGD, LS | Vidal | 183 | 39 | 0 | 28 |
| six-head CNN, SGD, MGDA | Baco | 225 | 0 | 13 | 10 |
| six-head CNN, SGD, MGDA | Cab Franc | 1 | 172 | 1 | 76 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 1 | 244 | 4 |
| six-head CNN, SGD, MGDA | Vidal | 22 | 33 | 9 | 186 |
| six-head CNN, SGD, MGDA-GN | Baco | 209 | 0 | 1 | 38 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 15 | 163 | 11 | 61 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 5 | 2 | 240 | 3 |
| six-head CNN, SGD, MGDA-GN | Vidal | 48 | 4 | 12 | 186 |
| six-head CNN, SGD, MGDA-LN | Baco | 242 | 0 | 1 | 5 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 185 | 30 | 35 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 1 | 245 | 4 |
| six-head CNN, SGD, MGDA-LN | Vidal | 43 | 8 | 25 | 174 |
| six-head CNN, SGD, MGDA-LGN | Baco | 208 | 0 | 20 | 20 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 19 | 161 | 23 | 47 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 29 | 21 | 10 | 190 |
| six-head CNN, SGD, SVD-PGA | Baco | 206 | 11 | 0 | 31 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 204 | 32 | 14 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 1 | 8 | 240 | 1 |
| six-head CNN, SGD, SVD-PGA | Vidal | 6 | 101 | 32 | 111 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 229 | 0 | 15 | 4 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 1 | 230 | 1 | 18 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 32 | 215 | 3 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 6 | 81 | 21 | 142 |
| six-head CNN, SGD, UPGrad | Baco | 231 | 0 | 8 | 9 |
| six-head CNN, SGD, UPGrad | Cab Franc | 7 | 190 | 8 | 45 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 1 | 244 | 5 |
| six-head CNN, SGD, UPGrad | Vidal | 32 | 14 | 5 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.517 [0.511, 0.524] | 0.663 [0.651, 0.671] | 0.442 [0.436, 0.450] | 0.381 [0.375, 0.385] | 0.484 [0.476, 0.489] |
| six-head CNN, SGD, MGDA | 0.607 [0.592, 0.623] | 0.486 [0.459, 0.514] | 0.669 [0.651, 0.688] | 0.432 [0.413, 0.452] | 0.458 [0.437, 0.480] |
| six-head CNN, SGD, MGDA-GN | 0.594 [0.578, 0.610] | 0.667 [0.643, 0.686] | 0.556 [0.535, 0.576] | 0.437 [0.422, 0.451] | 0.528 [0.512, 0.544] |
| six-head CNN, SGD, MGDA-LN | 0.603 [0.587, 0.619] | 0.710 [0.682, 0.737] | 0.548 [0.527, 0.568] | 0.448 [0.434, 0.463] | 0.549 [0.531, 0.567] |
| six-head CNN, SGD, MGDA-LGN | 0.639 [0.623, 0.654] | 0.718 [0.686, 0.749] | 0.598 [0.580, 0.615] | 0.480 [0.465, 0.495] | 0.575 [0.556, 0.594] |
| six-head CNN, SGD, SVD-PGA | 0.624 [0.608, 0.638] | 0.604 [0.576, 0.627] | 0.635 [0.617, 0.651] | 0.461 [0.444, 0.476] | 0.523 [0.504, 0.540] |
| six-head CNN, SGD, OSNMF-PGA | 0.600 [0.583, 0.616] | 0.671 [0.643, 0.698] | 0.564 [0.544, 0.584] | 0.443 [0.427, 0.458] | 0.534 [0.515, 0.552] |
| six-head CNN, SGD, UPGrad | 0.582 [0.572, 0.591] | 0.678 [0.667, 0.690] | 0.531 [0.517, 0.544] | 0.428 [0.420, 0.436] | 0.525 [0.516, 0.533] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 169 | 86 | 275 | 218 |
| six-head CNN, SGD, MGDA | 124 | 131 | 163 | 330 |
| six-head CNN, SGD, MGDA-GN | 170 | 85 | 219 | 274 |
| six-head CNN, SGD, MGDA-LN | 181 | 74 | 223 | 270 |
| six-head CNN, SGD, MGDA-LGN | 183 | 72 | 198 | 295 |
| six-head CNN, SGD, SVD-PGA | 154 | 101 | 180 | 313 |
| six-head CNN, SGD, OSNMF-PGA | 171 | 84 | 215 | 278 |
| six-head CNN, SGD, UPGrad | 173 | 82 | 231 | 262 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.485 [0.476, 0.494] | 0.660 [0.648, 0.668] | 0.425 [0.414, 0.437] | 0.284 [0.278, 0.289] | 0.397 [0.390, 0.402] |
| six-head CNN, SGD, MGDA | 0.703 [0.691, 0.715] | 0.484 [0.457, 0.512] | 0.779 [0.767, 0.791] | 0.431 [0.411, 0.451] | 0.456 [0.433, 0.478] |
| six-head CNN, SGD, MGDA-GN | 0.685 [0.672, 0.698] | 0.664 [0.641, 0.688] | 0.693 [0.677, 0.709] | 0.427 [0.412, 0.442] | 0.520 [0.504, 0.535] |
| six-head CNN, SGD, MGDA-LN | 0.694 [0.681, 0.707] | 0.707 [0.680, 0.734] | 0.690 [0.675, 0.705] | 0.440 [0.425, 0.456] | 0.543 [0.524, 0.560] |
| six-head CNN, SGD, MGDA-LGN | 0.655 [0.641, 0.669] | 0.715 [0.684, 0.746] | 0.635 [0.617, 0.651] | 0.403 [0.389, 0.418] | 0.515 [0.497, 0.534] |
| six-head CNN, SGD, SVD-PGA | 0.694 [0.681, 0.707] | 0.602 [0.574, 0.629] | 0.726 [0.712, 0.741] | 0.431 [0.414, 0.449] | 0.502 [0.483, 0.521] |
| six-head CNN, SGD, OSNMF-PGA | 0.678 [0.663, 0.692] | 0.668 [0.641, 0.695] | 0.682 [0.664, 0.699] | 0.420 [0.404, 0.436] | 0.516 [0.497, 0.534] |
| six-head CNN, SGD, UPGrad | 0.629 [0.618, 0.640] | 0.676 [0.660, 0.688] | 0.613 [0.600, 0.627] | 0.376 [0.366, 0.386] | 0.483 [0.473, 0.493] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 169 | 87 | 427 | 315 |
| six-head CNN, SGD, MGDA | 124 | 132 | 164 | 578 |
| six-head CNN, SGD, MGDA-GN | 170 | 86 | 228 | 514 |
| six-head CNN, SGD, MGDA-LN | 181 | 75 | 230 | 512 |
| six-head CNN, SGD, MGDA-LGN | 183 | 73 | 271 | 471 |
| six-head CNN, SGD, SVD-PGA | 154 | 102 | 203 | 539 |
| six-head CNN, SGD, OSNMF-PGA | 171 | 85 | 236 | 506 |
| six-head CNN, SGD, UPGrad | 173 | 83 | 287 | 455 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.470 [0.457, 0.484] | 0.330 [0.311, 0.350] | 0.717 [0.704, 0.731] | 0.673 [0.657, 0.689] | 0.443 [0.422, 0.464] |
| six-head CNN, SGD, MGDA | 0.711 [0.698, 0.723] | 0.774 [0.757, 0.790] | 0.601 [0.579, 0.623] | 0.774 [0.764, 0.784] | 0.774 [0.763, 0.785] |
| six-head CNN, SGD, MGDA-GN | 0.632 [0.617, 0.647] | 0.554 [0.537, 0.571] | 0.770 [0.745, 0.798] | 0.810 [0.792, 0.828] | 0.658 [0.642, 0.673] |
| six-head CNN, SGD, MGDA-LN | 0.654 [0.638, 0.669] | 0.644 [0.623, 0.664] | 0.673 [0.648, 0.695] | 0.777 [0.762, 0.790] | 0.704 [0.688, 0.718] |
| six-head CNN, SGD, MGDA-LGN | 0.676 [0.662, 0.691] | 0.699 [0.680, 0.716] | 0.637 [0.615, 0.662] | 0.773 [0.760, 0.785] | 0.734 [0.720, 0.747] |
| six-head CNN, SGD, SVD-PGA | 0.637 [0.625, 0.649] | 0.559 [0.543, 0.575] | 0.776 [0.756, 0.795] | 0.815 [0.800, 0.828] | 0.663 [0.650, 0.676] |
| six-head CNN, SGD, OSNMF-PGA | 0.642 [0.627, 0.657] | 0.586 [0.567, 0.604] | 0.742 [0.720, 0.765] | 0.800 [0.785, 0.816] | 0.676 [0.661, 0.692] |
| six-head CNN, SGD, UPGrad | 0.650 [0.635, 0.664] | 0.564 [0.545, 0.581] | 0.803 [0.781, 0.825] | 0.835 [0.819, 0.850] | 0.673 [0.657, 0.688] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 210 | 427 | 102 | 259 |
| six-head CNN, SGD, MGDA | 493 | 144 | 144 | 217 |
| six-head CNN, SGD, MGDA-GN | 353 | 284 | 83 | 278 |
| six-head CNN, SGD, MGDA-LN | 410 | 227 | 118 | 243 |
| six-head CNN, SGD, MGDA-LGN | 445 | 192 | 131 | 230 |
| six-head CNN, SGD, SVD-PGA | 356 | 281 | 81 | 280 |
| six-head CNN, SGD, OSNMF-PGA | 373 | 264 | 93 | 268 |
| six-head CNN, SGD, UPGrad | 359 | 278 | 71 | 290 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.468 [0.455, 0.481] | 0.242 [0.222, 0.263] | 0.722 [0.707, 0.736] | 0.495 [0.469, 0.520] | 0.325 [0.303, 0.348] |
| six-head CNN, SGD, MGDA | 0.630 [0.614, 0.646] | 0.644 [0.621, 0.667] | 0.614 [0.591, 0.636] | 0.652 [0.637, 0.668] | 0.648 [0.631, 0.665] |
| six-head CNN, SGD, MGDA-GN | 0.529 [0.511, 0.548] | 0.298 [0.273, 0.326] | 0.790 [0.761, 0.815] | 0.615 [0.578, 0.651] | 0.401 [0.372, 0.432] |
| six-head CNN, SGD, MGDA-LN | 0.570 [0.551, 0.588] | 0.465 [0.437, 0.492] | 0.688 [0.665, 0.713] | 0.626 [0.602, 0.648] | 0.533 [0.509, 0.557] |
| six-head CNN, SGD, MGDA-LGN | 0.602 [0.586, 0.618] | 0.558 [0.535, 0.581] | 0.651 [0.625, 0.673] | 0.642 [0.624, 0.661] | 0.597 [0.579, 0.617] |
| six-head CNN, SGD, SVD-PGA | 0.541 [0.527, 0.556] | 0.316 [0.295, 0.336] | 0.795 [0.776, 0.815] | 0.635 [0.607, 0.662] | 0.422 [0.399, 0.444] |
| six-head CNN, SGD, OSNMF-PGA | 0.557 [0.540, 0.575] | 0.379 [0.354, 0.404] | 0.759 [0.736, 0.781] | 0.638 [0.611, 0.667] | 0.475 [0.449, 0.501] |
| six-head CNN, SGD, UPGrad | 0.560 [0.543, 0.578] | 0.328 [0.303, 0.354] | 0.821 [0.798, 0.844] | 0.674 [0.642, 0.706] | 0.441 [0.414, 0.467] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 96 | 300 | 98 | 254 |
| six-head CNN, SGD, MGDA | 255 | 141 | 136 | 216 |
| six-head CNN, SGD, MGDA-GN | 118 | 278 | 74 | 278 |
| six-head CNN, SGD, MGDA-LN | 184 | 212 | 110 | 242 |
| six-head CNN, SGD, MGDA-LGN | 221 | 175 | 123 | 229 |
| six-head CNN, SGD, SVD-PGA | 125 | 271 | 72 | 280 |
| six-head CNN, SGD, OSNMF-PGA | 150 | 246 | 85 | 267 |
| six-head CNN, SGD, UPGrad | 130 | 266 | 63 | 289 |
