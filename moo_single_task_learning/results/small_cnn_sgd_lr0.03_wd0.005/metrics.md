# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.851 [0.832, 0.870] |
| six-head CNN, SGD, MGDA | 0.854 [0.838, 0.870] |
| six-head CNN, SGD, MGDA-GN | 0.861 [0.843, 0.877] |
| six-head CNN, SGD, MGDA-LN | 0.829 [0.814, 0.844] |
| six-head CNN, SGD, MGDA-LGN | 0.822 [0.804, 0.840] |
| six-head CNN, SGD, SVD-PGA | 0.853 [0.836, 0.870] |
| six-head CNN, SGD, OSNMF-PGA | 0.870 [0.855, 0.885] |
| six-head CNN, SGD, UPGrad | 0.871 [0.856, 0.885] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.948 | 0.959 |
| six-head CNN, SGD, LS | Cab Franc | 0.800 | 0.826 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.863 |
| six-head CNN, SGD, LS | Vidal | 0.676 | 0.744 |
| six-head CNN, SGD, MGDA | Baco | 0.988 | 0.935 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.764 | 0.780 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.944 | 0.971 |
| six-head CNN, SGD, MGDA | Vidal | 0.720 | 0.726 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.976 | 0.992 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.756 | 0.840 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.952 | 0.878 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.760 | 0.736 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.899 | 0.885 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.820 | 0.727 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.980 | 0.939 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.616 | 0.759 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.935 | 0.987 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.692 | 0.794 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.856 | 0.918 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.804 | 0.644 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.931 | 0.943 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.744 | 0.838 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.972 | 0.868 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.764 | 0.761 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.996 | 0.876 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.908 | 0.772 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.980 | 0.972 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.596 | 0.876 |
| six-head CNN, SGD, UPGrad | Baco | 0.931 | 0.983 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.852 | 0.780 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.984 | 0.950 |
| six-head CNN, SGD, UPGrad | Vidal | 0.716 | 0.775 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 235 | 0 | 1 | 12 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 200 | 9 | 41 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, LS | Vidal | 10 | 42 | 29 | 169 |
| six-head CNN, SGD, MGDA | Baco | 245 | 0 | 0 | 3 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 191 | 3 | 56 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 4 | 236 | 9 |
| six-head CNN, SGD, MGDA | Vidal | 16 | 50 | 4 | 180 |
| six-head CNN, SGD, MGDA-GN | Baco | 242 | 0 | 3 | 3 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 189 | 8 | 53 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 238 | 12 |
| six-head CNN, SGD, MGDA-GN | Vidal | 2 | 36 | 22 | 190 |
| six-head CNN, SGD, MGDA-LN | Baco | 223 | 0 | 12 | 13 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 8 | 205 | 3 | 34 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 2 | 1 | 245 | 2 |
| six-head CNN, SGD, MGDA-LN | Vidal | 19 | 76 | 1 | 154 |
| six-head CNN, SGD, MGDA-LGN | Baco | 232 | 0 | 6 | 10 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 173 | 5 | 72 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 7 | 214 | 29 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 3 | 38 | 8 | 201 |
| six-head CNN, SGD, SVD-PGA | Baco | 231 | 0 | 12 | 5 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 186 | 16 | 48 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, SVD-PGA | Vidal | 14 | 36 | 9 | 191 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 1 | 227 | 3 | 19 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 3 | 0 | 245 | 2 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 31 | 67 | 3 | 149 |
| six-head CNN, SGD, UPGrad | Baco | 231 | 0 | 5 | 12 |
| six-head CNN, SGD, UPGrad | Cab Franc | 1 | 213 | 0 | 36 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, SGD, UPGrad | Vidal | 3 | 60 | 8 | 179 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.603 [0.587, 0.619] | 0.627 [0.600, 0.655] | 0.590 [0.572, 0.609] | 0.442 [0.425, 0.458] | 0.519 [0.498, 0.538] |
| six-head CNN, SGD, MGDA | 0.638 [0.626, 0.648] | 0.533 [0.510, 0.553] | 0.692 [0.680, 0.706] | 0.472 [0.457, 0.486] | 0.501 [0.483, 0.517] |
| six-head CNN, SGD, MGDA-GN | 0.627 [0.618, 0.635] | 0.643 [0.627, 0.655] | 0.619 [0.606, 0.631] | 0.466 [0.456, 0.475] | 0.540 [0.530, 0.550] |
| six-head CNN, SGD, MGDA-LN | 0.560 [0.544, 0.576] | 0.761 [0.733, 0.788] | 0.456 [0.436, 0.477] | 0.420 [0.407, 0.432] | 0.541 [0.524, 0.557] |
| six-head CNN, SGD, MGDA-LGN | 0.659 [0.642, 0.675] | 0.749 [0.725, 0.773] | 0.613 [0.590, 0.635] | 0.500 [0.483, 0.516] | 0.600 [0.582, 0.615] |
| six-head CNN, SGD, SVD-PGA | 0.620 [0.606, 0.636] | 0.694 [0.667, 0.718] | 0.582 [0.562, 0.600] | 0.462 [0.448, 0.477] | 0.555 [0.538, 0.571] |
| six-head CNN, SGD, OSNMF-PGA | 0.618 [0.604, 0.630] | 0.682 [0.663, 0.702] | 0.584 [0.568, 0.600] | 0.459 [0.447, 0.471] | 0.549 [0.535, 0.562] |
| six-head CNN, SGD, UPGrad | 0.608 [0.590, 0.627] | 0.698 [0.663, 0.729] | 0.562 [0.540, 0.584] | 0.452 [0.434, 0.469] | 0.549 [0.526, 0.570] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 160 | 95 | 202 | 291 |
| six-head CNN, SGD, MGDA | 136 | 119 | 152 | 341 |
| six-head CNN, SGD, MGDA-GN | 164 | 91 | 188 | 305 |
| six-head CNN, SGD, MGDA-LN | 194 | 61 | 268 | 225 |
| six-head CNN, SGD, MGDA-LGN | 191 | 64 | 191 | 302 |
| six-head CNN, SGD, SVD-PGA | 177 | 78 | 206 | 287 |
| six-head CNN, SGD, OSNMF-PGA | 174 | 81 | 205 | 288 |
| six-head CNN, SGD, UPGrad | 178 | 77 | 216 | 277 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.700 [0.688, 0.711] | 0.625 [0.598, 0.652] | 0.726 [0.714, 0.739] | 0.441 [0.425, 0.456] | 0.517 [0.498, 0.536] |
| six-head CNN, SGD, MGDA | 0.715 [0.705, 0.725] | 0.531 [0.508, 0.551] | 0.779 [0.767, 0.791] | 0.453 [0.436, 0.470] | 0.489 [0.471, 0.506] |
| six-head CNN, SGD, MGDA-GN | 0.677 [0.668, 0.685] | 0.641 [0.625, 0.656] | 0.690 [0.679, 0.699] | 0.416 [0.406, 0.426] | 0.505 [0.493, 0.515] |
| six-head CNN, SGD, MGDA-LN | 0.630 [0.614, 0.646] | 0.758 [0.727, 0.785] | 0.586 [0.566, 0.605] | 0.387 [0.373, 0.402] | 0.513 [0.495, 0.530] |
| six-head CNN, SGD, MGDA-LGN | 0.655 [0.638, 0.672] | 0.750 [0.723, 0.773] | 0.623 [0.601, 0.644] | 0.407 [0.391, 0.423] | 0.527 [0.511, 0.545] |
| six-head CNN, SGD, SVD-PGA | 0.688 [0.673, 0.702] | 0.691 [0.664, 0.715] | 0.687 [0.670, 0.704] | 0.433 [0.416, 0.450] | 0.532 [0.514, 0.551] |
| six-head CNN, SGD, OSNMF-PGA | 0.693 [0.681, 0.705] | 0.680 [0.660, 0.699] | 0.698 [0.683, 0.712] | 0.437 [0.423, 0.451] | 0.532 [0.518, 0.547] |
| six-head CNN, SGD, UPGrad | 0.672 [0.655, 0.689] | 0.695 [0.660, 0.730] | 0.664 [0.646, 0.683] | 0.417 [0.399, 0.436] | 0.521 [0.499, 0.543] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 160 | 96 | 203 | 539 |
| six-head CNN, SGD, MGDA | 136 | 120 | 164 | 578 |
| six-head CNN, SGD, MGDA-GN | 164 | 92 | 230 | 512 |
| six-head CNN, SGD, MGDA-LN | 194 | 62 | 307 | 435 |
| six-head CNN, SGD, MGDA-LGN | 192 | 64 | 280 | 462 |
| six-head CNN, SGD, SVD-PGA | 177 | 79 | 232 | 510 |
| six-head CNN, SGD, OSNMF-PGA | 174 | 82 | 224 | 518 |
| six-head CNN, SGD, UPGrad | 178 | 78 | 249 | 493 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.668 [0.653, 0.683] | 0.630 [0.611, 0.647] | 0.737 [0.712, 0.762] | 0.808 [0.793, 0.824] | 0.708 [0.693, 0.722] |
| six-head CNN, SGD, MGDA | 0.680 [0.665, 0.695] | 0.683 [0.662, 0.702] | 0.676 [0.654, 0.701] | 0.788 [0.776, 0.802] | 0.732 [0.717, 0.745] |
| six-head CNN, SGD, MGDA-GN | 0.639 [0.625, 0.653] | 0.527 [0.509, 0.546] | 0.837 [0.817, 0.856] | 0.851 [0.834, 0.867] | 0.651 [0.634, 0.667] |
| six-head CNN, SGD, MGDA-LN | 0.692 [0.679, 0.704] | 0.697 [0.681, 0.713] | 0.684 [0.662, 0.706] | 0.796 [0.784, 0.808] | 0.743 [0.732, 0.755] |
| six-head CNN, SGD, MGDA-LGN | 0.654 [0.637, 0.670] | 0.582 [0.562, 0.604] | 0.781 [0.756, 0.806] | 0.824 [0.807, 0.842] | 0.683 [0.665, 0.700] |
| six-head CNN, SGD, SVD-PGA | 0.677 [0.663, 0.691] | 0.664 [0.645, 0.683] | 0.701 [0.681, 0.723] | 0.797 [0.785, 0.809] | 0.724 [0.710, 0.738] |
| six-head CNN, SGD, OSNMF-PGA | 0.690 [0.676, 0.705] | 0.705 [0.689, 0.722] | 0.665 [0.637, 0.693] | 0.788 [0.774, 0.803] | 0.744 [0.732, 0.757] |
| six-head CNN, SGD, UPGrad | 0.697 [0.683, 0.711] | 0.691 [0.673, 0.708] | 0.709 [0.687, 0.731] | 0.807 [0.795, 0.821] | 0.745 [0.731, 0.758] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 401 | 236 | 95 | 266 |
| six-head CNN, SGD, MGDA | 435 | 202 | 117 | 244 |
| six-head CNN, SGD, MGDA-GN | 336 | 301 | 59 | 302 |
| six-head CNN, SGD, MGDA-LN | 444 | 193 | 114 | 247 |
| six-head CNN, SGD, MGDA-LGN | 371 | 266 | 79 | 282 |
| six-head CNN, SGD, SVD-PGA | 423 | 214 | 108 | 253 |
| six-head CNN, SGD, OSNMF-PGA | 449 | 188 | 121 | 240 |
| six-head CNN, SGD, UPGrad | 440 | 197 | 105 | 256 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.580 [0.561, 0.598] | 0.424 [0.396, 0.449] | 0.756 [0.730, 0.781] | 0.661 [0.634, 0.690] | 0.517 [0.491, 0.542] |
| six-head CNN, SGD, MGDA | 0.591 [0.572, 0.611] | 0.503 [0.475, 0.530] | 0.690 [0.665, 0.713] | 0.646 [0.624, 0.669] | 0.565 [0.541, 0.589] |
| six-head CNN, SGD, MGDA-GN | 0.557 [0.541, 0.572] | 0.295 [0.273, 0.318] | 0.852 [0.832, 0.872] | 0.692 [0.659, 0.725] | 0.414 [0.388, 0.440] |
| six-head CNN, SGD, MGDA-LN | 0.607 [0.591, 0.623] | 0.528 [0.505, 0.551] | 0.696 [0.670, 0.719] | 0.661 [0.643, 0.681] | 0.587 [0.568, 0.606] |
| six-head CNN, SGD, MGDA-LGN | 0.579 [0.560, 0.598] | 0.384 [0.356, 0.412] | 0.798 [0.776, 0.824] | 0.682 [0.652, 0.712] | 0.491 [0.463, 0.519] |
| six-head CNN, SGD, SVD-PGA | 0.596 [0.580, 0.614] | 0.490 [0.465, 0.515] | 0.716 [0.693, 0.736] | 0.660 [0.639, 0.680] | 0.562 [0.540, 0.585] |
| six-head CNN, SGD, OSNMF-PGA | 0.602 [0.584, 0.620] | 0.530 [0.505, 0.556] | 0.682 [0.653, 0.710] | 0.652 [0.630, 0.675] | 0.585 [0.564, 0.606] |
| six-head CNN, SGD, UPGrad | 0.610 [0.591, 0.628] | 0.505 [0.477, 0.533] | 0.727 [0.705, 0.753] | 0.676 [0.653, 0.699] | 0.578 [0.553, 0.601] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 168 | 228 | 86 | 266 |
| six-head CNN, SGD, MGDA | 199 | 197 | 109 | 243 |
| six-head CNN, SGD, MGDA-GN | 117 | 279 | 52 | 300 |
| six-head CNN, SGD, MGDA-LN | 209 | 187 | 107 | 245 |
| six-head CNN, SGD, MGDA-LGN | 152 | 244 | 71 | 281 |
| six-head CNN, SGD, SVD-PGA | 194 | 202 | 100 | 252 |
| six-head CNN, SGD, OSNMF-PGA | 210 | 186 | 112 | 240 |
| six-head CNN, SGD, UPGrad | 200 | 196 | 96 | 256 |
