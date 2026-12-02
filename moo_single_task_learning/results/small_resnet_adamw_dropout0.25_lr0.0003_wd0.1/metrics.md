# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.899 [0.886, 0.912] |
| six-head small ResNet, AdamW, MGDA | 0.853 [0.837, 0.868] |
| six-head small ResNet, AdamW, MGDA-GN | 0.826 [0.808, 0.843] |
| six-head small ResNet, AdamW, MGDA-LN | 0.822 [0.806, 0.839] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.839 [0.825, 0.852] |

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
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.996 | 0.957 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.904 | 0.651 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.852 | 0.973 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.604 | 0.868 |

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
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 247 | 0 | 1 | 0 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 2 | 226 | 2 | 20 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 1 | 33 | 213 | 3 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 8 | 88 | 3 | 151 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.583 [0.567, 0.600] | 0.714 [0.690, 0.737] | 0.515 [0.493, 0.538] | 0.432 [0.418, 0.447] | 0.538 [0.522, 0.554] |
| six-head small ResNet, AdamW, MGDA | 0.576 [0.557, 0.595] | 0.557 [0.518, 0.592] | 0.586 [0.566, 0.604] | 0.410 [0.390, 0.431] | 0.473 [0.446, 0.497] |
| six-head small ResNet, AdamW, MGDA-GN | 0.611 [0.598, 0.626] | 0.667 [0.643, 0.690] | 0.582 [0.566, 0.598] | 0.452 [0.439, 0.466] | 0.539 [0.523, 0.554] |
| six-head small ResNet, AdamW, MGDA-LN | 0.636 [0.623, 0.650] | 0.816 [0.792, 0.839] | 0.544 [0.527, 0.560] | 0.480 [0.469, 0.492] | 0.605 [0.591, 0.618] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.540 [0.521, 0.557] | 0.741 [0.710, 0.769] | 0.436 [0.414, 0.458] | 0.405 [0.391, 0.418] | 0.524 [0.506, 0.540] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 182 | 73 | 239 | 254 |
| six-head small ResNet, AdamW, MGDA | 142 | 113 | 204 | 289 |
| six-head small ResNet, AdamW, MGDA-GN | 170 | 85 | 206 | 287 |
| six-head small ResNet, AdamW, MGDA-LN | 208 | 47 | 225 | 268 |
| six-head small ResNet, AdamW, MGDA-LGN | 189 | 66 | 278 | 215 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.601 [0.585, 0.617] | 0.711 [0.688, 0.734] | 0.563 [0.543, 0.582] | 0.360 [0.346, 0.373] | 0.478 [0.462, 0.493] |
| six-head small ResNet, AdamW, MGDA | 0.655 [0.639, 0.670] | 0.555 [0.516, 0.590] | 0.690 [0.674, 0.706] | 0.382 [0.361, 0.401] | 0.452 [0.426, 0.476] |
| six-head small ResNet, AdamW, MGDA-GN | 0.706 [0.696, 0.716] | 0.664 [0.641, 0.688] | 0.721 [0.710, 0.733] | 0.451 [0.438, 0.465] | 0.537 [0.521, 0.553] |
| six-head small ResNet, AdamW, MGDA-LN | 0.716 [0.705, 0.727] | 0.812 [0.789, 0.832] | 0.683 [0.670, 0.697] | 0.470 [0.457, 0.482] | 0.595 [0.580, 0.609] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.591 [0.574, 0.608] | 0.738 [0.711, 0.766] | 0.540 [0.520, 0.561] | 0.357 [0.343, 0.371] | 0.481 [0.464, 0.498] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 182 | 74 | 324 | 418 |
| six-head small ResNet, AdamW, MGDA | 142 | 114 | 230 | 512 |
| six-head small ResNet, AdamW, MGDA-GN | 170 | 86 | 207 | 535 |
| six-head small ResNet, AdamW, MGDA-LN | 208 | 48 | 235 | 507 |
| six-head small ResNet, AdamW, MGDA-LGN | 189 | 67 | 341 | 401 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.654 [0.638, 0.669] | 0.565 [0.545, 0.584] | 0.812 [0.789, 0.837] | 0.841 [0.824, 0.859] | 0.676 [0.658, 0.692] |
| six-head small ResNet, AdamW, MGDA | 0.672 [0.658, 0.686] | 0.708 [0.691, 0.724] | 0.609 [0.587, 0.634] | 0.762 [0.750, 0.774] | 0.734 [0.722, 0.746] |
| six-head small ResNet, AdamW, MGDA-GN | 0.663 [0.650, 0.675] | 0.584 [0.567, 0.601] | 0.803 [0.784, 0.820] | 0.840 [0.826, 0.852] | 0.689 [0.675, 0.702] |
| six-head small ResNet, AdamW, MGDA-LN | 0.674 [0.657, 0.690] | 0.658 [0.636, 0.680] | 0.704 [0.676, 0.729] | 0.797 [0.781, 0.811] | 0.721 [0.704, 0.737] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.647 [0.630, 0.664] | 0.556 [0.535, 0.575] | 0.809 [0.778, 0.839] | 0.837 [0.815, 0.860] | 0.668 [0.650, 0.685] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 360 | 277 | 68 | 293 |
| six-head small ResNet, AdamW, MGDA | 451 | 186 | 141 | 220 |
| six-head small ResNet, AdamW, MGDA-GN | 372 | 265 | 71 | 290 |
| six-head small ResNet, AdamW, MGDA-LN | 419 | 218 | 107 | 254 |
| six-head small ResNet, AdamW, MGDA-LGN | 354 | 283 | 69 | 292 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.566 [0.547, 0.586] | 0.331 [0.303, 0.361] | 0.830 [0.807, 0.852] | 0.686 [0.650, 0.721] | 0.446 [0.415, 0.477] |
| six-head small ResNet, AdamW, MGDA | 0.576 [0.557, 0.595] | 0.533 [0.508, 0.561] | 0.625 [0.602, 0.651] | 0.615 [0.596, 0.635] | 0.571 [0.549, 0.593] |
| six-head small ResNet, AdamW, MGDA-GN | 0.570 [0.555, 0.586] | 0.343 [0.321, 0.369] | 0.824 [0.804, 0.841] | 0.687 [0.660, 0.713] | 0.458 [0.432, 0.484] |
| six-head small ResNet, AdamW, MGDA-LN | 0.600 [0.582, 0.619] | 0.495 [0.465, 0.525] | 0.719 [0.693, 0.744] | 0.664 [0.642, 0.688] | 0.567 [0.543, 0.593] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.553 [0.532, 0.575] | 0.308 [0.278, 0.338] | 0.830 [0.798, 0.858] | 0.670 [0.625, 0.713] | 0.422 [0.388, 0.454] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 131 | 265 | 60 | 292 |
| six-head small ResNet, AdamW, MGDA | 211 | 185 | 132 | 220 |
| six-head small ResNet, AdamW, MGDA-GN | 136 | 260 | 62 | 290 |
| six-head small ResNet, AdamW, MGDA-LN | 196 | 200 | 99 | 253 |
| six-head small ResNet, AdamW, MGDA-LGN | 122 | 274 | 60 | 292 |
