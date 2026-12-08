# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.443 [0.426, 0.460] |
| six-head small ResNet, SGD, MGDA | 0.852 [0.835, 0.869] |
| six-head small ResNet, SGD, MGDA-GN | 0.814 [0.798, 0.830] |
| six-head small ResNet, SGD, MGDA-LN | 0.789 [0.768, 0.808] |
| six-head small ResNet, SGD, MGDA-LGN | 0.817 [0.801, 0.833] |
| six-head small ResNet, SGD, SVD-PGA | 0.777 [0.759, 0.795] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.799 [0.782, 0.816] |
| six-head small ResNet, SGD, UPGrad | 0.780 [0.759, 0.801] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.270 | 0.985 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.452 | 0.850 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.784 | 0.356 |
| six-head small ResNet, SGD, LS | Vidal | 0.264 | 0.267 |
| six-head small ResNet, SGD, MGDA | Baco | 0.996 | 0.911 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.676 | 0.918 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.968 | 0.883 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.768 | 0.714 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.815 | 0.856 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.704 | 0.946 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.912 | 0.923 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.824 | 0.626 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.931 | 0.856 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.612 | 0.789 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.876 | 0.890 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.736 | 0.639 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.976 | 0.846 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.624 | 0.902 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.984 | 0.840 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.684 | 0.695 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.944 | 0.830 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.716 | 0.755 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.928 | 0.903 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.520 | 0.586 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.940 | 0.987 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.724 | 0.670 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.920 | 0.958 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.612 | 0.607 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.875 | 0.825 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.656 | 0.896 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.972 | 0.774 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.616 | 0.647 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 67 | 5 | 59 | 117 |
| six-head small ResNet, SGD, LS | Cab Franc | 1 | 113 | 121 | 15 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 5 | 196 | 49 |
| six-head small ResNet, SGD, LS | Vidal | 0 | 10 | 174 | 66 |
| six-head small ResNet, SGD, MGDA | Baco | 247 | 0 | 0 | 1 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 169 | 11 | 70 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 2 | 242 | 6 |
| six-head small ResNet, SGD, MGDA | Vidal | 24 | 13 | 21 | 192 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 202 | 1 | 12 | 33 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 176 | 2 | 72 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 1 | 3 | 228 | 18 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 33 | 6 | 5 | 206 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 231 | 0 | 2 | 15 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 3 | 153 | 20 | 74 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 2 | 14 | 219 | 15 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 34 | 27 | 5 | 184 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 242 | 0 | 5 | 1 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 156 | 24 | 70 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 246 | 4 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 44 | 17 | 18 | 171 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 234 | 0 | 2 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 2 | 179 | 1 | 68 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 6 | 232 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 46 | 52 | 22 | 130 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 233 | 0 | 0 | 15 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 181 | 2 | 67 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 1 | 2 | 230 | 17 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 2 | 87 | 8 | 153 |
| six-head small ResNet, SGD, UPGrad | Baco | 217 | 0 | 0 | 31 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 164 | 40 | 46 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 243 | 7 |
| six-head small ResNet, SGD, UPGrad | Vidal | 46 | 19 | 31 | 154 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.559 [0.551, 0.567] | 0.541 [0.529, 0.549] | 0.568 [0.556, 0.580] | 0.393 [0.385, 0.401] | 0.455 [0.447, 0.463] |
| six-head small ResNet, SGD, MGDA | 0.560 [0.543, 0.576] | 0.576 [0.545, 0.604] | 0.552 [0.531, 0.572] | 0.399 [0.383, 0.416] | 0.472 [0.451, 0.492] |
| six-head small ResNet, SGD, MGDA-GN | 0.603 [0.588, 0.616] | 0.627 [0.604, 0.647] | 0.590 [0.572, 0.606] | 0.442 [0.428, 0.455] | 0.519 [0.502, 0.533] |
| six-head small ResNet, SGD, MGDA-LN | 0.559 [0.545, 0.572] | 0.588 [0.569, 0.608] | 0.544 [0.527, 0.562] | 0.400 [0.388, 0.412] | 0.476 [0.462, 0.490] |
| six-head small ResNet, SGD, MGDA-LGN | 0.623 [0.604, 0.640] | 0.584 [0.557, 0.612] | 0.643 [0.621, 0.665] | 0.458 [0.438, 0.478] | 0.514 [0.492, 0.534] |
| six-head small ResNet, SGD, SVD-PGA | 0.580 [0.568, 0.592] | 0.651 [0.631, 0.671] | 0.544 [0.527, 0.560] | 0.425 [0.413, 0.436] | 0.514 [0.500, 0.527] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.564 [0.547, 0.582] | 0.694 [0.667, 0.722] | 0.497 [0.475, 0.519] | 0.416 [0.403, 0.431] | 0.521 [0.504, 0.538] |
| six-head small ResNet, SGD, UPGrad | 0.555 [0.540, 0.571] | 0.651 [0.624, 0.675] | 0.505 [0.487, 0.525] | 0.405 [0.392, 0.418] | 0.499 [0.483, 0.515] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 138 | 117 | 213 | 280 |
| six-head small ResNet, SGD, MGDA | 147 | 108 | 221 | 272 |
| six-head small ResNet, SGD, MGDA-GN | 160 | 95 | 202 | 291 |
| six-head small ResNet, SGD, MGDA-LN | 150 | 105 | 225 | 268 |
| six-head small ResNet, SGD, MGDA-LGN | 149 | 106 | 176 | 317 |
| six-head small ResNet, SGD, SVD-PGA | 166 | 89 | 225 | 268 |
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 78 | 248 | 245 |
| six-head small ResNet, SGD, UPGrad | 166 | 89 | 244 | 249 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.525 [0.511, 0.538] | 0.539 [0.527, 0.551] | 0.520 [0.503, 0.538] | 0.279 [0.271, 0.288] | 0.368 [0.359, 0.377] |
| six-head small ResNet, SGD, MGDA | 0.562 [0.546, 0.578] | 0.574 [0.543, 0.605] | 0.558 [0.539, 0.577] | 0.309 [0.295, 0.324] | 0.402 [0.383, 0.421] |
| six-head small ResNet, SGD, MGDA-GN | 0.683 [0.670, 0.696] | 0.625 [0.602, 0.648] | 0.704 [0.689, 0.718] | 0.421 [0.406, 0.437] | 0.503 [0.487, 0.520] |
| six-head small ResNet, SGD, MGDA-LN | 0.611 [0.595, 0.626] | 0.586 [0.566, 0.605] | 0.620 [0.600, 0.639] | 0.347 [0.333, 0.361] | 0.436 [0.420, 0.451] |
| six-head small ResNet, SGD, MGDA-LGN | 0.637 [0.620, 0.653] | 0.582 [0.551, 0.609] | 0.656 [0.636, 0.677] | 0.369 [0.350, 0.386] | 0.452 [0.430, 0.470] |
| six-head small ResNet, SGD, SVD-PGA | 0.616 [0.602, 0.629] | 0.648 [0.629, 0.668] | 0.605 [0.588, 0.621] | 0.362 [0.350, 0.374] | 0.464 [0.451, 0.478] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.632 [0.615, 0.648] | 0.691 [0.660, 0.719] | 0.612 [0.592, 0.632] | 0.381 [0.365, 0.396] | 0.491 [0.472, 0.509] |
| six-head small ResNet, SGD, UPGrad | 0.619 [0.607, 0.632] | 0.648 [0.621, 0.672] | 0.609 [0.596, 0.624] | 0.364 [0.352, 0.377] | 0.466 [0.450, 0.481] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 138 | 118 | 356 | 386 |
| six-head small ResNet, SGD, MGDA | 147 | 109 | 328 | 414 |
| six-head small ResNet, SGD, MGDA-GN | 160 | 96 | 220 | 522 |
| six-head small ResNet, SGD, MGDA-LN | 150 | 106 | 282 | 460 |
| six-head small ResNet, SGD, MGDA-LGN | 149 | 107 | 255 | 487 |
| six-head small ResNet, SGD, SVD-PGA | 166 | 90 | 293 | 449 |
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 79 | 288 | 454 |
| six-head small ResNet, SGD, UPGrad | 166 | 90 | 290 | 452 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.616 [0.605, 0.627] | 0.721 [0.706, 0.735] | 0.432 [0.413, 0.452] | 0.691 [0.683, 0.699] | 0.706 [0.696, 0.715] |
| six-head small ResNet, SGD, MGDA | 0.683 [0.667, 0.699] | 0.677 [0.655, 0.695] | 0.695 [0.670, 0.720] | 0.797 [0.783, 0.811] | 0.732 [0.716, 0.746] |
| six-head small ResNet, SGD, MGDA-GN | 0.667 [0.652, 0.681] | 0.651 [0.634, 0.667] | 0.695 [0.665, 0.723] | 0.790 [0.774, 0.806] | 0.714 [0.701, 0.727] |
| six-head small ResNet, SGD, MGDA-LN | 0.648 [0.631, 0.664] | 0.733 [0.711, 0.754] | 0.499 [0.471, 0.526] | 0.721 [0.709, 0.732] | 0.727 [0.712, 0.741] |
| six-head small ResNet, SGD, MGDA-LGN | 0.667 [0.654, 0.680] | 0.691 [0.675, 0.706] | 0.626 [0.601, 0.648] | 0.765 [0.753, 0.777] | 0.726 [0.714, 0.738] |
| six-head small ResNet, SGD, SVD-PGA | 0.626 [0.610, 0.642] | 0.538 [0.518, 0.559] | 0.781 [0.753, 0.812] | 0.813 [0.793, 0.834] | 0.648 [0.630, 0.665] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.681 [0.668, 0.695] | 0.661 [0.645, 0.675] | 0.717 [0.690, 0.742] | 0.805 [0.790, 0.820] | 0.726 [0.714, 0.738] |
| six-head small ResNet, SGD, UPGrad | 0.654 [0.638, 0.669] | 0.617 [0.597, 0.637] | 0.720 [0.695, 0.745] | 0.796 [0.780, 0.810] | 0.695 [0.678, 0.711] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 459 | 178 | 205 | 156 |
| six-head small ResNet, SGD, MGDA | 431 | 206 | 110 | 251 |
| six-head small ResNet, SGD, MGDA-GN | 415 | 222 | 110 | 251 |
| six-head small ResNet, SGD, MGDA-LN | 467 | 170 | 181 | 180 |
| six-head small ResNet, SGD, MGDA-LGN | 440 | 197 | 135 | 226 |
| six-head small ResNet, SGD, SVD-PGA | 343 | 294 | 79 | 282 |
| six-head small ResNet, SGD, OSNMF-PGA | 421 | 216 | 102 | 259 |
| six-head small ResNet, SGD, UPGrad | 393 | 244 | 101 | 260 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.524 [0.513, 0.535] | 0.598 [0.586, 0.609] | 0.440 [0.420, 0.460] | 0.546 [0.536, 0.556] | 0.571 [0.561, 0.579] |
| six-head small ResNet, SGD, MGDA | 0.618 [0.600, 0.635] | 0.538 [0.513, 0.563] | 0.707 [0.685, 0.730] | 0.674 [0.654, 0.695] | 0.598 [0.577, 0.620] |
| six-head small ResNet, SGD, MGDA-GN | 0.576 [0.557, 0.595] | 0.457 [0.432, 0.482] | 0.710 [0.682, 0.739] | 0.640 [0.615, 0.667] | 0.533 [0.511, 0.555] |
| six-head small ResNet, SGD, MGDA-LN | 0.576 [0.557, 0.595] | 0.639 [0.614, 0.664] | 0.506 [0.480, 0.531] | 0.593 [0.576, 0.609] | 0.615 [0.596, 0.633] |
| six-head small ResNet, SGD, MGDA-LGN | 0.579 [0.563, 0.595] | 0.525 [0.505, 0.545] | 0.639 [0.614, 0.662] | 0.621 [0.602, 0.639] | 0.569 [0.552, 0.586] |
| six-head small ResNet, SGD, SVD-PGA | 0.520 [0.499, 0.541] | 0.270 [0.242, 0.303] | 0.801 [0.770, 0.832] | 0.605 [0.560, 0.648] | 0.373 [0.339, 0.410] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.587 [0.568, 0.606] | 0.455 [0.429, 0.480] | 0.736 [0.710, 0.764] | 0.659 [0.633, 0.687] | 0.538 [0.514, 0.561] |
| six-head small ResNet, SGD, UPGrad | 0.578 [0.559, 0.596] | 0.439 [0.412, 0.467] | 0.733 [0.710, 0.756] | 0.649 [0.625, 0.675] | 0.524 [0.499, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 237 | 159 | 197 | 155 |
| six-head small ResNet, SGD, MGDA | 213 | 183 | 103 | 249 |
| six-head small ResNet, SGD, MGDA-GN | 181 | 215 | 102 | 250 |
| six-head small ResNet, SGD, MGDA-LN | 253 | 143 | 174 | 178 |
| six-head small ResNet, SGD, MGDA-LGN | 208 | 188 | 127 | 225 |
| six-head small ResNet, SGD, SVD-PGA | 107 | 289 | 70 | 282 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 216 | 93 | 259 |
| six-head small ResNet, SGD, UPGrad | 174 | 222 | 94 | 258 |
