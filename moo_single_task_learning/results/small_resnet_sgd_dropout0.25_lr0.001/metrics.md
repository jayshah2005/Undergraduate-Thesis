# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.897 [0.885, 0.909] |
| six-head small ResNet, SGD, MGDA | 0.862 [0.848, 0.876] |
| six-head small ResNet, SGD, MGDA-GN | 0.860 [0.845, 0.875] |
| six-head small ResNet, SGD, MGDA-LN | 0.848 [0.832, 0.863] |
| six-head small ResNet, SGD, MGDA-LGN | 0.881 [0.866, 0.894] |
| six-head small ResNet, SGD, SVD-PGA | 0.884 [0.870, 0.897] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.882 [0.868, 0.894] |
| six-head small ResNet, SGD, UPGrad | 0.904 [0.892, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.960 | 0.960 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.908 | 0.850 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.916 | 0.996 |
| six-head small ResNet, SGD, LS | Vidal | 0.804 | 0.794 |
| six-head small ResNet, SGD, MGDA | Baco | 0.984 | 0.931 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.720 | 0.829 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.968 | 0.968 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.776 | 0.721 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.923 | 1.000 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.800 | 0.775 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.952 | 0.912 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.764 | 0.764 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.976 | 0.996 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.836 | 0.741 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.888 | 0.925 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.692 | 0.742 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.960 | 1.000 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.876 | 0.768 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.952 | 0.964 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.736 | 0.807 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.960 | 0.983 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.824 | 0.808 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.964 | 0.949 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.788 | 0.798 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.956 | 1.000 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.828 | 0.796 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.941 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.798 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.968 | 1.000 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.892 | 0.817 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.956 | 0.956 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.851 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 238 | 0 | 0 | 10 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 227 | 1 | 22 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 1 | 229 | 20 |
| six-head small ResNet, SGD, LS | Vidal | 10 | 39 | 0 | 201 |
| six-head small ResNet, SGD, MGDA | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 180 | 6 | 64 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head small ResNet, SGD, MGDA | Vidal | 18 | 37 | 1 | 194 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 229 | 0 | 17 | 2 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 200 | 3 | 47 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0 | 56 | 3 | 191 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 242 | 0 | 5 | 1 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 209 | 6 | 35 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 4 | 222 | 24 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 1 | 69 | 7 | 173 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 238 | 0 | 3 | 7 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 219 | 4 | 27 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0 | 64 | 2 | 184 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 238 | 0 | 8 | 2 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 206 | 4 | 40 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 241 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 4 | 48 | 1 | 197 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 237 | 0 | 10 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 207 | 4 | 39 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 239 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 52 | 1 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 240 | 0 | 7 | 1 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 223 | 4 | 23 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 239 | 11 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 50 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.584 [0.571, 0.598] | 0.671 [0.655, 0.686] | 0.540 [0.521, 0.558] | 0.430 [0.418, 0.442] | 0.524 [0.511, 0.536] |
| six-head small ResNet, SGD, MGDA | 0.599 [0.578, 0.620] | 0.529 [0.494, 0.565] | 0.635 [0.609, 0.661] | 0.429 [0.404, 0.453] | 0.474 [0.447, 0.501] |
| six-head small ResNet, SGD, MGDA-GN | 0.533 [0.512, 0.553] | 0.718 [0.682, 0.753] | 0.438 [0.414, 0.462] | 0.398 [0.381, 0.413] | 0.512 [0.491, 0.532] |
| six-head small ResNet, SGD, MGDA-LN | 0.638 [0.618, 0.658] | 0.804 [0.773, 0.835] | 0.552 [0.525, 0.578] | 0.481 [0.464, 0.499] | 0.602 [0.582, 0.623] |
| six-head small ResNet, SGD, MGDA-LGN | 0.552 [0.527, 0.575] | 0.667 [0.624, 0.710] | 0.493 [0.465, 0.521] | 0.405 [0.383, 0.425] | 0.504 [0.476, 0.530] |
| six-head small ResNet, SGD, SVD-PGA | 0.544 [0.523, 0.566] | 0.706 [0.667, 0.741] | 0.460 [0.434, 0.487] | 0.404 [0.387, 0.421] | 0.514 [0.492, 0.535] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.529 [0.508, 0.551] | 0.706 [0.667, 0.745] | 0.438 [0.414, 0.465] | 0.394 [0.377, 0.411] | 0.506 [0.482, 0.529] |
| six-head small ResNet, SGD, UPGrad | 0.592 [0.575, 0.610] | 0.698 [0.675, 0.725] | 0.538 [0.515, 0.560] | 0.438 [0.424, 0.454] | 0.539 [0.522, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 84 | 227 | 266 |
| six-head small ResNet, SGD, MGDA | 135 | 120 | 180 | 313 |
| six-head small ResNet, SGD, MGDA-GN | 183 | 72 | 277 | 216 |
| six-head small ResNet, SGD, MGDA-LN | 205 | 50 | 221 | 272 |
| six-head small ResNet, SGD, MGDA-LGN | 170 | 85 | 250 | 243 |
| six-head small ResNet, SGD, SVD-PGA | 180 | 75 | 266 | 227 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 75 | 277 | 216 |
| six-head small ResNet, SGD, UPGrad | 178 | 77 | 228 | 265 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.625 [0.611, 0.639] | 0.668 [0.648, 0.684] | 0.611 [0.593, 0.628] | 0.372 [0.360, 0.384] | 0.478 [0.465, 0.490] |
| six-head small ResNet, SGD, MGDA | 0.692 [0.677, 0.709] | 0.527 [0.488, 0.566] | 0.749 [0.730, 0.767] | 0.421 [0.397, 0.445] | 0.468 [0.440, 0.496] |
| six-head small ResNet, SGD, MGDA-GN | 0.603 [0.585, 0.621] | 0.715 [0.680, 0.750] | 0.565 [0.544, 0.585] | 0.362 [0.345, 0.378] | 0.480 [0.458, 0.501] |
| six-head small ResNet, SGD, MGDA-LN | 0.703 [0.686, 0.721] | 0.801 [0.766, 0.832] | 0.670 [0.648, 0.690] | 0.456 [0.438, 0.475] | 0.581 [0.560, 0.603] |
| six-head small ResNet, SGD, MGDA-LGN | 0.600 [0.580, 0.620] | 0.664 [0.621, 0.707] | 0.578 [0.554, 0.601] | 0.352 [0.332, 0.372] | 0.460 [0.434, 0.486] |
| six-head small ResNet, SGD, SVD-PGA | 0.611 [0.593, 0.629] | 0.703 [0.664, 0.738] | 0.580 [0.558, 0.601] | 0.366 [0.349, 0.383] | 0.481 [0.459, 0.503] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.596 [0.577, 0.614] | 0.703 [0.664, 0.742] | 0.559 [0.539, 0.581] | 0.355 [0.338, 0.371] | 0.472 [0.449, 0.494] |
| six-head small ResNet, SGD, UPGrad | 0.658 [0.642, 0.674] | 0.695 [0.672, 0.723] | 0.646 [0.627, 0.663] | 0.404 [0.388, 0.420] | 0.511 [0.494, 0.529] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 85 | 289 | 453 |
| six-head small ResNet, SGD, MGDA | 135 | 121 | 186 | 556 |
| six-head small ResNet, SGD, MGDA-GN | 183 | 73 | 323 | 419 |
| six-head small ResNet, SGD, MGDA-LN | 205 | 51 | 245 | 497 |
| six-head small ResNet, SGD, MGDA-LGN | 170 | 86 | 313 | 429 |
| six-head small ResNet, SGD, SVD-PGA | 180 | 76 | 312 | 430 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 76 | 327 | 415 |
| six-head small ResNet, SGD, UPGrad | 178 | 78 | 263 | 479 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.667 [0.657, 0.676] | 0.612 [0.600, 0.623] | 0.765 [0.748, 0.781] | 0.821 [0.810, 0.831] | 0.701 [0.691, 0.711] |
| six-head small ResNet, SGD, MGDA | 0.668 [0.655, 0.681] | 0.688 [0.669, 0.705] | 0.634 [0.618, 0.654] | 0.768 [0.759, 0.779] | 0.726 [0.713, 0.738] |
| six-head small ResNet, SGD, MGDA-GN | 0.687 [0.675, 0.700] | 0.669 [0.653, 0.684] | 0.720 [0.701, 0.740] | 0.808 [0.797, 0.820] | 0.732 [0.720, 0.744] |
| six-head small ResNet, SGD, MGDA-LN | 0.653 [0.636, 0.669] | 0.614 [0.592, 0.634] | 0.723 [0.698, 0.748] | 0.796 [0.781, 0.811] | 0.693 [0.676, 0.709] |
| six-head small ResNet, SGD, MGDA-LGN | 0.700 [0.684, 0.716] | 0.686 [0.664, 0.706] | 0.726 [0.698, 0.751] | 0.815 [0.800, 0.830] | 0.745 [0.730, 0.760] |
| six-head small ResNet, SGD, SVD-PGA | 0.693 [0.679, 0.707] | 0.666 [0.648, 0.681] | 0.742 [0.720, 0.765] | 0.820 [0.806, 0.834] | 0.735 [0.721, 0.748] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.674 [0.658, 0.690] | 0.686 [0.667, 0.705] | 0.654 [0.626, 0.681] | 0.778 [0.763, 0.793] | 0.729 [0.715, 0.743] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.656, 0.679] | 0.628 [0.612, 0.642] | 0.740 [0.720, 0.759] | 0.810 [0.798, 0.822] | 0.707 [0.695, 0.719] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 390 | 247 | 85 | 276 |
| six-head small ResNet, SGD, MGDA | 438 | 199 | 132 | 229 |
| six-head small ResNet, SGD, MGDA-GN | 426 | 211 | 101 | 260 |
| six-head small ResNet, SGD, MGDA-LN | 391 | 246 | 100 | 261 |
| six-head small ResNet, SGD, MGDA-LGN | 437 | 200 | 99 | 262 |
| six-head small ResNet, SGD, SVD-PGA | 424 | 213 | 93 | 268 |
| six-head small ResNet, SGD, OSNMF-PGA | 437 | 200 | 125 | 236 |
| six-head small ResNet, SGD, UPGrad | 400 | 237 | 94 | 267 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.570 [0.557, 0.583] | 0.379 [0.361, 0.399] | 0.784 [0.767, 0.798] | 0.664 [0.643, 0.684] | 0.482 [0.464, 0.502] |
| six-head small ResNet, SGD, MGDA | 0.580 [0.564, 0.596] | 0.518 [0.492, 0.543] | 0.651 [0.634, 0.670] | 0.625 [0.608, 0.642] | 0.566 [0.546, 0.587] |
| six-head small ResNet, SGD, MGDA-GN | 0.602 [0.587, 0.618] | 0.480 [0.457, 0.503] | 0.739 [0.719, 0.759] | 0.674 [0.655, 0.694] | 0.560 [0.539, 0.580] |
| six-head small ResNet, SGD, MGDA-LN | 0.556 [0.536, 0.576] | 0.396 [0.366, 0.427] | 0.736 [0.710, 0.761] | 0.628 [0.598, 0.657] | 0.486 [0.456, 0.515] |
| six-head small ResNet, SGD, MGDA-LGN | 0.622 [0.602, 0.642] | 0.515 [0.485, 0.545] | 0.741 [0.716, 0.767] | 0.692 [0.667, 0.716] | 0.590 [0.565, 0.615] |
| six-head small ResNet, SGD, SVD-PGA | 0.610 [0.592, 0.627] | 0.477 [0.452, 0.503] | 0.759 [0.736, 0.781] | 0.690 [0.667, 0.713] | 0.564 [0.542, 0.586] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.587 [0.566, 0.607] | 0.513 [0.485, 0.540] | 0.670 [0.639, 0.699] | 0.636 [0.612, 0.660] | 0.568 [0.543, 0.591] |
| six-head small ResNet, SGD, UPGrad | 0.571 [0.555, 0.586] | 0.407 [0.384, 0.429] | 0.756 [0.736, 0.776] | 0.652 [0.629, 0.673] | 0.501 [0.478, 0.523] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 150 | 246 | 76 | 276 |
| six-head small ResNet, SGD, MGDA | 205 | 191 | 123 | 229 |
| six-head small ResNet, SGD, MGDA-GN | 190 | 206 | 92 | 260 |
| six-head small ResNet, SGD, MGDA-LN | 157 | 239 | 93 | 259 |
| six-head small ResNet, SGD, MGDA-LGN | 204 | 192 | 91 | 261 |
| six-head small ResNet, SGD, SVD-PGA | 189 | 207 | 85 | 267 |
| six-head small ResNet, SGD, OSNMF-PGA | 203 | 193 | 116 | 236 |
| six-head small ResNet, SGD, UPGrad | 161 | 235 | 86 | 266 |
