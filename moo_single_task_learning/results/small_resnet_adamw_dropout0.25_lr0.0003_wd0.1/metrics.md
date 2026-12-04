# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.899 [0.886, 0.912] |
| six-head small ResNet, AdamW, MGDA | 0.853 [0.837, 0.868] |
| six-head small ResNet, AdamW, MGDA-GN | 0.826 [0.808, 0.843] |
| six-head small ResNet, AdamW, MGDA-LN | 0.822 [0.806, 0.839] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.844 [0.831, 0.857] |
| six-head small ResNet, AdamW, SVD-PGA | 0.777 [0.758, 0.794] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.878 [0.863, 0.892] |
| six-head small ResNet, AdamW, UPGrad | 0.897 [0.889, 0.905] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.964 | 0.988 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.844 | 0.841 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.960 | 0.968 |
| six-head small ResNet, AdamW, LS | Vidal | 0.828 | 0.805 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.871 | 1.000 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.908 | 0.698 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.908 | 0.954 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.724 | 0.826 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.887 | 0.940 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.688 | 0.775 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.980 | 0.928 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.748 | 0.673 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.802 | 0.909 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.804 | 0.804 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.984 | 0.769 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.696 | 0.833 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.992 | 0.972 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.908 | 0.658 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.860 | 0.973 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.616 | 0.860 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.810 | 0.910 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.824 | 0.749 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.968 | 0.756 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.504 | 0.692 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.956 | 0.988 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.876 | 0.768 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.972 | 0.946 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.708 | 0.819 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.992 | 0.799 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.812 | 0.931 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.988 | 0.932 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.796 | 0.961 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 239 | 0 | 6 | 3 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 211 | 2 | 37 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 0 | 240 | 10 |
| six-head small ResNet, AdamW, LS | Vidal | 3 | 40 | 0 | 207 |
| six-head small ResNet, AdamW, MGDA | Baco | 216 | 11 | 10 | 11 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 227 | 1 | 22 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 18 | 227 | 5 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0 | 69 | 0 | 181 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 220 | 0 | 9 | 19 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 4 | 172 | 5 | 69 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 2 | 245 | 3 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 10 | 48 | 5 | 187 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 199 | 0 | 39 | 10 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 2 | 201 | 24 | 23 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 1 | 1 | 246 | 2 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 17 | 48 | 11 | 174 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 246 | 0 | 1 | 1 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 227 | 2 | 21 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 1 | 31 | 215 | 3 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 6 | 87 | 3 | 154 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 201 | 7 | 27 | 13 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0 | 206 | 9 | 35 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 20 | 62 | 42 | 126 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 237 | 1 | 0 | 10 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0 | 219 | 8 | 23 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0 | 1 | 243 | 6 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 3 | 64 | 6 | 177 |
| six-head small ResNet, AdamW, UPGrad | Baco | 246 | 0 | 2 | 0 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 24 | 203 | 16 | 7 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 2 | 0 | 247 | 1 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 36 | 15 | 0 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.583 [0.567, 0.600] | 0.714 [0.690, 0.737] | 0.515 [0.493, 0.538] | 0.432 [0.418, 0.447] | 0.538 [0.522, 0.554] |
| six-head small ResNet, AdamW, MGDA | 0.576 [0.557, 0.595] | 0.557 [0.518, 0.592] | 0.586 [0.566, 0.604] | 0.410 [0.390, 0.431] | 0.473 [0.446, 0.497] |
| six-head small ResNet, AdamW, MGDA-GN | 0.611 [0.598, 0.626] | 0.667 [0.643, 0.690] | 0.582 [0.566, 0.598] | 0.452 [0.439, 0.466] | 0.539 [0.523, 0.554] |
| six-head small ResNet, AdamW, MGDA-LN | 0.636 [0.623, 0.650] | 0.816 [0.792, 0.839] | 0.544 [0.527, 0.560] | 0.480 [0.469, 0.492] | 0.605 [0.591, 0.618] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.531 [0.515, 0.547] | 0.694 [0.671, 0.718] | 0.446 [0.426, 0.469] | 0.393 [0.381, 0.405] | 0.502 [0.486, 0.516] |
| six-head small ResNet, AdamW, SVD-PGA | 0.596 [0.576, 0.615] | 0.690 [0.659, 0.718] | 0.548 [0.521, 0.574] | 0.441 [0.424, 0.458] | 0.538 [0.518, 0.557] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.608 [0.596, 0.622] | 0.859 [0.835, 0.878] | 0.479 [0.465, 0.495] | 0.460 [0.451, 0.470] | 0.599 [0.587, 0.611] |
| six-head small ResNet, AdamW, UPGrad | 0.591 [0.568, 0.615] | 0.616 [0.576, 0.651] | 0.578 [0.550, 0.609] | 0.430 [0.408, 0.454] | 0.506 [0.481, 0.532] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 182 | 73 | 239 | 254 |
| six-head small ResNet, AdamW, MGDA | 142 | 113 | 204 | 289 |
| six-head small ResNet, AdamW, MGDA-GN | 170 | 85 | 206 | 287 |
| six-head small ResNet, AdamW, MGDA-LN | 208 | 47 | 225 | 268 |
| six-head small ResNet, AdamW, MGDA-LGN | 177 | 78 | 273 | 220 |
| six-head small ResNet, AdamW, SVD-PGA | 176 | 79 | 223 | 270 |
| six-head small ResNet, AdamW, OSNMF-PGA | 219 | 36 | 257 | 236 |
| six-head small ResNet, AdamW, UPGrad | 157 | 98 | 208 | 285 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.601 [0.585, 0.617] | 0.711 [0.688, 0.734] | 0.563 [0.543, 0.582] | 0.360 [0.346, 0.373] | 0.478 [0.462, 0.493] |
| six-head small ResNet, AdamW, MGDA | 0.655 [0.639, 0.670] | 0.555 [0.516, 0.590] | 0.690 [0.674, 0.706] | 0.382 [0.361, 0.401] | 0.452 [0.426, 0.476] |
| six-head small ResNet, AdamW, MGDA-GN | 0.706 [0.696, 0.716] | 0.664 [0.641, 0.688] | 0.721 [0.710, 0.733] | 0.451 [0.438, 0.465] | 0.537 [0.521, 0.553] |
| six-head small ResNet, AdamW, MGDA-LN | 0.716 [0.705, 0.727] | 0.812 [0.789, 0.832] | 0.683 [0.670, 0.697] | 0.470 [0.457, 0.482] | 0.595 [0.580, 0.609] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.588 [0.573, 0.604] | 0.691 [0.668, 0.715] | 0.553 [0.534, 0.571] | 0.348 [0.336, 0.361] | 0.463 [0.448, 0.478] |
| six-head small ResNet, AdamW, SVD-PGA | 0.668 [0.650, 0.685] | 0.688 [0.660, 0.715] | 0.662 [0.642, 0.682] | 0.412 [0.394, 0.430] | 0.515 [0.495, 0.534] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.701 [0.691, 0.711] | 0.855 [0.832, 0.875] | 0.648 [0.636, 0.660] | 0.456 [0.446, 0.467] | 0.595 [0.582, 0.608] |
| six-head small ResNet, AdamW, UPGrad | 0.641 [0.621, 0.662] | 0.613 [0.574, 0.649] | 0.651 [0.627, 0.675] | 0.377 [0.356, 0.399] | 0.467 [0.443, 0.492] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 182 | 74 | 324 | 418 |
| six-head small ResNet, AdamW, MGDA | 142 | 114 | 230 | 512 |
| six-head small ResNet, AdamW, MGDA-GN | 170 | 86 | 207 | 535 |
| six-head small ResNet, AdamW, MGDA-LN | 208 | 48 | 235 | 507 |
| six-head small ResNet, AdamW, MGDA-LGN | 177 | 79 | 332 | 410 |
| six-head small ResNet, AdamW, SVD-PGA | 176 | 80 | 251 | 491 |
| six-head small ResNet, AdamW, OSNMF-PGA | 219 | 37 | 261 | 481 |
| six-head small ResNet, AdamW, UPGrad | 157 | 99 | 259 | 483 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.654 [0.638, 0.669] | 0.565 [0.545, 0.584] | 0.812 [0.789, 0.837] | 0.841 [0.824, 0.859] | 0.676 [0.658, 0.692] |
| six-head small ResNet, AdamW, MGDA | 0.672 [0.658, 0.686] | 0.708 [0.691, 0.724] | 0.609 [0.587, 0.634] | 0.762 [0.750, 0.774] | 0.734 [0.722, 0.746] |
| six-head small ResNet, AdamW, MGDA-GN | 0.663 [0.650, 0.675] | 0.584 [0.567, 0.601] | 0.803 [0.784, 0.820] | 0.840 [0.826, 0.852] | 0.689 [0.675, 0.702] |
| six-head small ResNet, AdamW, MGDA-LN | 0.674 [0.657, 0.690] | 0.658 [0.636, 0.680] | 0.704 [0.676, 0.729] | 0.797 [0.781, 0.811] | 0.721 [0.704, 0.737] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.665 [0.651, 0.679] | 0.597 [0.581, 0.612] | 0.787 [0.759, 0.814] | 0.832 [0.814, 0.850] | 0.695 [0.681, 0.708] |
| six-head small ResNet, AdamW, SVD-PGA | 0.668 [0.650, 0.685] | 0.628 [0.608, 0.650] | 0.740 [0.709, 0.767] | 0.810 [0.791, 0.827] | 0.707 [0.690, 0.724] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.631 [0.615, 0.646] | 0.512 [0.491, 0.531] | 0.842 [0.817, 0.864] | 0.851 [0.832, 0.870] | 0.639 [0.621, 0.656] |
| six-head small ResNet, AdamW, UPGrad | 0.670 [0.653, 0.686] | 0.623 [0.603, 0.644] | 0.753 [0.723, 0.781] | 0.817 [0.798, 0.836] | 0.707 [0.691, 0.723] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 360 | 277 | 68 | 293 |
| six-head small ResNet, AdamW, MGDA | 451 | 186 | 141 | 220 |
| six-head small ResNet, AdamW, MGDA-GN | 372 | 265 | 71 | 290 |
| six-head small ResNet, AdamW, MGDA-LN | 419 | 218 | 107 | 254 |
| six-head small ResNet, AdamW, MGDA-LGN | 380 | 257 | 77 | 284 |
| six-head small ResNet, AdamW, SVD-PGA | 400 | 237 | 94 | 267 |
| six-head small ResNet, AdamW, OSNMF-PGA | 326 | 311 | 57 | 304 |
| six-head small ResNet, AdamW, UPGrad | 397 | 240 | 89 | 272 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.566 [0.547, 0.586] | 0.331 [0.303, 0.361] | 0.830 [0.807, 0.852] | 0.686 [0.650, 0.721] | 0.446 [0.415, 0.477] |
| six-head small ResNet, AdamW, MGDA | 0.576 [0.557, 0.595] | 0.533 [0.508, 0.561] | 0.625 [0.602, 0.651] | 0.615 [0.596, 0.635] | 0.571 [0.549, 0.593] |
| six-head small ResNet, AdamW, MGDA-GN | 0.570 [0.555, 0.586] | 0.343 [0.321, 0.369] | 0.824 [0.804, 0.841] | 0.687 [0.660, 0.713] | 0.458 [0.432, 0.484] |
| six-head small ResNet, AdamW, MGDA-LN | 0.600 [0.582, 0.619] | 0.495 [0.465, 0.525] | 0.719 [0.693, 0.744] | 0.664 [0.642, 0.688] | 0.567 [0.543, 0.593] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.567 [0.548, 0.586] | 0.354 [0.328, 0.379] | 0.807 [0.778, 0.835] | 0.673 [0.638, 0.709] | 0.464 [0.437, 0.489] |
| six-head small ResNet, AdamW, SVD-PGA | 0.576 [0.555, 0.598] | 0.417 [0.386, 0.449] | 0.756 [0.724, 0.784] | 0.657 [0.626, 0.690] | 0.510 [0.481, 0.540] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.555 [0.537, 0.572] | 0.283 [0.260, 0.308] | 0.861 [0.838, 0.884] | 0.696 [0.657, 0.735] | 0.402 [0.374, 0.432] |
| six-head small ResNet, AdamW, UPGrad | 0.576 [0.553, 0.599] | 0.402 [0.371, 0.434] | 0.773 [0.744, 0.801] | 0.665 [0.631, 0.701] | 0.501 [0.469, 0.531] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 131 | 265 | 60 | 292 |
| six-head small ResNet, AdamW, MGDA | 211 | 185 | 132 | 220 |
| six-head small ResNet, AdamW, MGDA-GN | 136 | 260 | 62 | 290 |
| six-head small ResNet, AdamW, MGDA-LN | 196 | 200 | 99 | 253 |
| six-head small ResNet, AdamW, MGDA-LGN | 140 | 256 | 68 | 284 |
| six-head small ResNet, AdamW, SVD-PGA | 165 | 231 | 86 | 266 |
| six-head small ResNet, AdamW, OSNMF-PGA | 112 | 284 | 49 | 303 |
| six-head small ResNet, AdamW, UPGrad | 159 | 237 | 80 | 272 |
