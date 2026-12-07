# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.705 [0.689, 0.721] |
| six-head CNN, SGD, MGDA | 0.846 [0.829, 0.862] |
| six-head CNN, SGD, MGDA-GN | 0.804 [0.788, 0.820] |
| six-head CNN, SGD, MGDA-LN | 0.872 [0.856, 0.888] |
| six-head CNN, SGD, MGDA-LGN | 0.804 [0.786, 0.822] |
| six-head CNN, SGD, SVD-PGA | 0.773 [0.758, 0.788] |
| six-head CNN, SGD, OSNMF-PGA | 0.824 [0.809, 0.840] |
| six-head CNN, SGD, UPGrad | 0.881 [0.865, 0.896] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.798 | 0.947 |
| six-head CNN, SGD, LS | Cab Franc | 0.656 | 0.607 |
| six-head CNN, SGD, LS | Chardonnay | 0.968 | 0.812 |
| six-head CNN, SGD, LS | Vidal | 0.400 | 0.452 |
| six-head CNN, SGD, MGDA | Baco | 0.931 | 0.959 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.720 | 0.826 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.976 | 0.891 |
| six-head CNN, SGD, MGDA | Vidal | 0.756 | 0.713 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.867 | 0.951 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.784 | 0.748 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.804 | 0.897 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.760 | 0.664 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.923 | 0.962 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.836 | 0.836 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.956 | 0.956 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.772 | 0.742 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.831 | 0.945 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.700 | 0.803 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.900 | 0.836 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.784 | 0.669 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.819 | 0.733 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.808 | 0.821 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.888 | 0.782 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.576 | 0.754 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.895 | 0.822 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.696 | 0.930 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.968 | 0.849 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.736 | 0.719 |
| six-head CNN, SGD, UPGrad | Baco | 0.931 | 0.906 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.852 | 0.855 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.920 | 0.920 |
| six-head CNN, SGD, UPGrad | Vidal | 0.820 | 0.840 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 198 | 0 | 1 | 49 |
| six-head CNN, SGD, LS | Cab Franc | 1 | 164 | 18 | 67 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 3 | 242 | 5 |
| six-head CNN, SGD, LS | Vidal | 10 | 103 | 37 | 100 |
| six-head CNN, SGD, MGDA | Baco | 231 | 0 | 6 | 11 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 180 | 11 | 59 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, MGDA | Vidal | 10 | 38 | 13 | 189 |
| six-head CNN, SGD, MGDA-GN | Baco | 215 | 0 | 18 | 15 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 196 | 3 | 51 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 19 | 201 | 30 |
| six-head CNN, SGD, MGDA-GN | Vidal | 11 | 47 | 2 | 190 |
| six-head CNN, SGD, MGDA-LN | Baco | 229 | 0 | 0 | 19 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 209 | 2 | 39 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 2 | 239 | 9 |
| six-head CNN, SGD, MGDA-LN | Vidal | 9 | 39 | 9 | 193 |
| six-head CNN, SGD, MGDA-LGN | Baco | 206 | 0 | 17 | 25 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 175 | 8 | 67 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 20 | 225 | 5 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 12 | 23 | 19 | 196 |
| six-head CNN, SGD, SVD-PGA | Baco | 203 | 1 | 42 | 2 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 21 | 202 | 2 | 25 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 6 | 2 | 222 | 20 |
| six-head CNN, SGD, SVD-PGA | Vidal | 47 | 41 | 18 | 144 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 222 | 0 | 14 | 12 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 2 | 174 | 21 | 53 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 46 | 12 | 8 | 184 |
| six-head CNN, SGD, UPGrad | Baco | 231 | 0 | 16 | 1 |
| six-head CNN, SGD, UPGrad | Cab Franc | 2 | 213 | 3 | 32 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 14 | 230 | 6 |
| six-head CNN, SGD, UPGrad | Vidal | 22 | 22 | 1 | 205 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.519 [0.504, 0.535] | 0.682 [0.663, 0.698] | 0.434 [0.414, 0.456] | 0.384 [0.373, 0.395] | 0.492 [0.479, 0.503] |
| six-head CNN, SGD, MGDA | 0.615 [0.598, 0.631] | 0.682 [0.651, 0.714] | 0.580 [0.560, 0.600] | 0.457 [0.440, 0.472] | 0.547 [0.526, 0.567] |
| six-head CNN, SGD, MGDA-GN | 0.634 [0.620, 0.647] | 0.584 [0.557, 0.612] | 0.659 [0.643, 0.675] | 0.470 [0.454, 0.486] | 0.521 [0.502, 0.540] |
| six-head CNN, SGD, MGDA-LN | 0.616 [0.604, 0.630] | 0.659 [0.631, 0.686] | 0.594 [0.580, 0.609] | 0.457 [0.444, 0.470] | 0.539 [0.522, 0.556] |
| six-head CNN, SGD, MGDA-LGN | 0.532 [0.512, 0.551] | 0.576 [0.549, 0.604] | 0.509 [0.483, 0.533] | 0.378 [0.361, 0.395] | 0.457 [0.436, 0.475] |
| six-head CNN, SGD, SVD-PGA | 0.594 [0.583, 0.604] | 0.655 [0.635, 0.675] | 0.562 [0.550, 0.576] | 0.436 [0.425, 0.446] | 0.524 [0.510, 0.535] |
| six-head CNN, SGD, OSNMF-PGA | 0.606 [0.592, 0.618] | 0.659 [0.639, 0.678] | 0.578 [0.560, 0.594] | 0.447 [0.435, 0.458] | 0.532 [0.518, 0.545] |
| six-head CNN, SGD, UPGrad | 0.663 [0.648, 0.679] | 0.663 [0.635, 0.694] | 0.663 [0.647, 0.682] | 0.504 [0.488, 0.523] | 0.573 [0.553, 0.593] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 81 | 279 | 214 |
| six-head CNN, SGD, MGDA | 174 | 81 | 207 | 286 |
| six-head CNN, SGD, MGDA-GN | 149 | 106 | 168 | 325 |
| six-head CNN, SGD, MGDA-LN | 168 | 87 | 200 | 293 |
| six-head CNN, SGD, MGDA-LGN | 147 | 108 | 242 | 251 |
| six-head CNN, SGD, SVD-PGA | 167 | 88 | 216 | 277 |
| six-head CNN, SGD, OSNMF-PGA | 168 | 87 | 208 | 285 |
| six-head CNN, SGD, UPGrad | 169 | 86 | 166 | 327 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.596 [0.581, 0.610] | 0.680 [0.660, 0.695] | 0.567 [0.549, 0.585] | 0.352 [0.340, 0.363] | 0.463 [0.450, 0.476] |
| six-head CNN, SGD, MGDA | 0.691 [0.675, 0.706] | 0.680 [0.648, 0.711] | 0.695 [0.678, 0.713] | 0.435 [0.416, 0.454] | 0.530 [0.508, 0.552] |
| six-head CNN, SGD, MGDA-GN | 0.724 [0.713, 0.734] | 0.582 [0.551, 0.609] | 0.774 [0.763, 0.784] | 0.470 [0.452, 0.486] | 0.520 [0.500, 0.539] |
| six-head CNN, SGD, MGDA-LN | 0.709 [0.699, 0.719] | 0.656 [0.625, 0.684] | 0.728 [0.718, 0.739] | 0.454 [0.440, 0.468] | 0.537 [0.519, 0.553] |
| six-head CNN, SGD, MGDA-LGN | 0.593 [0.576, 0.610] | 0.574 [0.547, 0.602] | 0.600 [0.580, 0.620] | 0.331 [0.316, 0.347] | 0.420 [0.402, 0.439] |
| six-head CNN, SGD, SVD-PGA | 0.687 [0.677, 0.697] | 0.652 [0.629, 0.672] | 0.699 [0.689, 0.710] | 0.428 [0.416, 0.440] | 0.517 [0.502, 0.529] |
| six-head CNN, SGD, OSNMF-PGA | 0.665 [0.653, 0.677] | 0.656 [0.637, 0.676] | 0.668 [0.654, 0.683] | 0.406 [0.393, 0.419] | 0.501 [0.487, 0.515] |
| six-head CNN, SGD, UPGrad | 0.721 [0.706, 0.735] | 0.660 [0.629, 0.688] | 0.743 [0.725, 0.757] | 0.469 [0.450, 0.489] | 0.549 [0.528, 0.569] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 82 | 321 | 421 |
| six-head CNN, SGD, MGDA | 174 | 82 | 226 | 516 |
| six-head CNN, SGD, MGDA-GN | 149 | 107 | 168 | 574 |
| six-head CNN, SGD, MGDA-LN | 168 | 88 | 202 | 540 |
| six-head CNN, SGD, MGDA-LGN | 147 | 109 | 297 | 445 |
| six-head CNN, SGD, SVD-PGA | 167 | 89 | 223 | 519 |
| six-head CNN, SGD, OSNMF-PGA | 168 | 88 | 246 | 496 |
| six-head CNN, SGD, UPGrad | 169 | 87 | 191 | 551 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.570 [0.555, 0.584] | 0.553 [0.532, 0.570] | 0.601 [0.579, 0.623] | 0.710 [0.696, 0.723] | 0.621 [0.606, 0.636] |
| six-head CNN, SGD, MGDA | 0.695 [0.683, 0.707] | 0.766 [0.754, 0.779] | 0.571 [0.546, 0.593] | 0.759 [0.748, 0.769] | 0.762 [0.753, 0.772] |
| six-head CNN, SGD, MGDA-GN | 0.631 [0.616, 0.647] | 0.564 [0.545, 0.582] | 0.751 [0.726, 0.776] | 0.800 [0.783, 0.816] | 0.661 [0.645, 0.678] |
| six-head CNN, SGD, MGDA-LN | 0.659 [0.644, 0.674] | 0.644 [0.626, 0.662] | 0.687 [0.665, 0.712] | 0.784 [0.771, 0.797] | 0.707 [0.693, 0.720] |
| six-head CNN, SGD, MGDA-LGN | 0.638 [0.621, 0.654] | 0.587 [0.565, 0.608] | 0.729 [0.701, 0.756] | 0.792 [0.775, 0.809] | 0.674 [0.657, 0.691] |
| six-head CNN, SGD, SVD-PGA | 0.619 [0.605, 0.634] | 0.590 [0.573, 0.608] | 0.670 [0.643, 0.698] | 0.760 [0.744, 0.776] | 0.664 [0.651, 0.678] |
| six-head CNN, SGD, OSNMF-PGA | 0.666 [0.651, 0.681] | 0.600 [0.579, 0.619] | 0.784 [0.765, 0.806] | 0.830 [0.816, 0.845] | 0.696 [0.680, 0.711] |
| six-head CNN, SGD, UPGrad | 0.688 [0.675, 0.702] | 0.658 [0.641, 0.673] | 0.742 [0.717, 0.767] | 0.818 [0.805, 0.834] | 0.729 [0.717, 0.742] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 352 | 285 | 144 | 217 |
| six-head CNN, SGD, MGDA | 488 | 149 | 155 | 206 |
| six-head CNN, SGD, MGDA-GN | 359 | 278 | 90 | 271 |
| six-head CNN, SGD, MGDA-LN | 410 | 227 | 113 | 248 |
| six-head CNN, SGD, MGDA-LGN | 374 | 263 | 98 | 263 |
| six-head CNN, SGD, SVD-PGA | 376 | 261 | 119 | 242 |
| six-head CNN, SGD, OSNMF-PGA | 382 | 255 | 78 | 283 |
| six-head CNN, SGD, UPGrad | 419 | 218 | 93 | 268 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.516 [0.499, 0.532] | 0.432 [0.407, 0.457] | 0.611 [0.588, 0.634] | 0.555 [0.534, 0.574] | 0.486 [0.463, 0.507] |
| six-head CNN, SGD, MGDA | 0.611 [0.595, 0.626] | 0.634 [0.614, 0.654] | 0.585 [0.560, 0.608] | 0.632 [0.617, 0.646] | 0.633 [0.618, 0.647] |
| six-head CNN, SGD, MGDA-GN | 0.528 [0.509, 0.547] | 0.316 [0.288, 0.343] | 0.767 [0.741, 0.793] | 0.604 [0.571, 0.637] | 0.415 [0.385, 0.443] |
| six-head CNN, SGD, MGDA-LN | 0.561 [0.544, 0.579] | 0.434 [0.407, 0.460] | 0.705 [0.682, 0.727] | 0.623 [0.599, 0.646] | 0.512 [0.487, 0.535] |
| six-head CNN, SGD, MGDA-LGN | 0.541 [0.520, 0.563] | 0.359 [0.328, 0.389] | 0.747 [0.719, 0.776] | 0.615 [0.581, 0.647] | 0.453 [0.420, 0.484] |
| six-head CNN, SGD, SVD-PGA | 0.513 [0.495, 0.531] | 0.361 [0.338, 0.384] | 0.685 [0.656, 0.710] | 0.563 [0.536, 0.590] | 0.440 [0.417, 0.463] |
| six-head CNN, SGD, OSNMF-PGA | 0.590 [0.574, 0.606] | 0.404 [0.379, 0.429] | 0.798 [0.776, 0.818] | 0.693 [0.667, 0.719] | 0.510 [0.485, 0.534] |
| six-head CNN, SGD, UPGrad | 0.603 [0.586, 0.620] | 0.465 [0.442, 0.487] | 0.759 [0.733, 0.784] | 0.684 [0.659, 0.709] | 0.553 [0.532, 0.574] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 171 | 225 | 137 | 215 |
| six-head CNN, SGD, MGDA | 251 | 145 | 146 | 206 |
| six-head CNN, SGD, MGDA-GN | 125 | 271 | 82 | 270 |
| six-head CNN, SGD, MGDA-LN | 172 | 224 | 104 | 248 |
| six-head CNN, SGD, MGDA-LGN | 142 | 254 | 89 | 263 |
| six-head CNN, SGD, SVD-PGA | 143 | 253 | 111 | 241 |
| six-head CNN, SGD, OSNMF-PGA | 160 | 236 | 71 | 281 |
| six-head CNN, SGD, UPGrad | 184 | 212 | 85 | 267 |
