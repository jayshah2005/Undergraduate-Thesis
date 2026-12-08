# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.463 [0.445, 0.480] |
| six-head small ResNet, SGD, MGDA | 0.852 [0.834, 0.870] |
| six-head small ResNet, SGD, MGDA-GN | 0.823 [0.806, 0.840] |
| six-head small ResNet, SGD, MGDA-LN | 0.815 [0.800, 0.830] |
| six-head small ResNet, SGD, MGDA-LGN | 0.865 [0.848, 0.881] |
| six-head small ResNet, SGD, SVD-PGA | 0.831 [0.814, 0.846] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.783 [0.768, 0.798] |
| six-head small ResNet, SGD, UPGrad | 0.927 [0.917, 0.938] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.560 | 0.885 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.584 | 0.441 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.304 | 0.394 |
| six-head small ResNet, SGD, LS | Vidal | 0.404 | 0.319 |
| six-head small ResNet, SGD, MGDA | Baco | 0.952 | 0.884 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.708 | 0.957 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.960 | 0.906 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.788 | 0.701 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.879 | 0.982 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.768 | 0.814 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.904 | 0.828 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.740 | 0.693 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.871 | 0.800 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.688 | 0.961 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.920 | 0.931 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.780 | 0.646 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.907 | 0.930 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.768 | 0.914 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.940 | 0.929 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.844 | 0.720 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.835 | 0.981 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.728 | 0.755 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.968 | 0.900 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.792 | 0.715 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.835 | 0.963 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.768 | 0.797 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.912 | 0.750 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.616 | 0.647 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.992 | 1.000 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.948 | 0.829 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.960 | 0.984 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.808 | 0.910 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 139 | 13 | 36 | 60 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 146 | 30 | 74 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 92 | 76 | 82 |
| six-head small ResNet, SGD, LS | Vidal | 18 | 80 | 51 | 101 |
| six-head small ResNet, SGD, MGDA | Baco | 236 | 0 | 0 | 12 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 177 | 11 | 62 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 0 | 240 | 10 |
| six-head small ResNet, SGD, MGDA | Vidal | 31 | 8 | 14 | 197 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 218 | 0 | 6 | 24 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 192 | 23 | 35 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 1 | 226 | 23 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 4 | 43 | 18 | 185 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 216 | 0 | 0 | 32 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 5 | 172 | 11 | 62 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 2 | 5 | 230 | 13 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 47 | 2 | 6 | 195 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 225 | 0 | 9 | 14 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 1 | 192 | 3 | 54 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 1 | 0 | 235 | 14 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 15 | 18 | 6 | 211 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 207 | 17 | 11 | 13 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 182 | 8 | 60 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 1 | 1 | 242 | 6 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 3 | 41 | 8 | 198 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 207 | 0 | 14 | 27 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 192 | 20 | 38 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 3 | 228 | 19 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 46 | 42 | 154 |
| six-head small ResNet, SGD, UPGrad | Baco | 246 | 1 | 1 | 0 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 237 | 2 | 11 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 47 | 1 | 202 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.552 [0.545, 0.557] | 0.518 [0.498, 0.533] | 0.570 [0.570, 0.570] | 0.384 [0.375, 0.391] | 0.441 [0.428, 0.451] |
| six-head small ResNet, SGD, MGDA | 0.612 [0.595, 0.630] | 0.635 [0.600, 0.667] | 0.600 [0.580, 0.621] | 0.451 [0.433, 0.469] | 0.528 [0.505, 0.548] |
| six-head small ResNet, SGD, MGDA-GN | 0.630 [0.615, 0.644] | 0.749 [0.718, 0.780] | 0.568 [0.554, 0.584] | 0.473 [0.459, 0.486] | 0.580 [0.560, 0.598] |
| six-head small ResNet, SGD, MGDA-LN | 0.579 [0.564, 0.594] | 0.788 [0.761, 0.816] | 0.471 [0.454, 0.487] | 0.435 [0.424, 0.446] | 0.561 [0.545, 0.576] |
| six-head small ResNet, SGD, MGDA-LGN | 0.602 [0.582, 0.622] | 0.694 [0.655, 0.729] | 0.554 [0.531, 0.576] | 0.446 [0.428, 0.464] | 0.543 [0.520, 0.566] |
| six-head small ResNet, SGD, SVD-PGA | 0.610 [0.596, 0.623] | 0.557 [0.533, 0.580] | 0.637 [0.623, 0.651] | 0.442 [0.428, 0.458] | 0.493 [0.476, 0.510] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.574 [0.560, 0.587] | 0.694 [0.671, 0.718] | 0.511 [0.495, 0.529] | 0.423 [0.412, 0.436] | 0.526 [0.511, 0.542] |
| six-head small ResNet, SGD, UPGrad | 0.591 [0.576, 0.606] | 0.659 [0.635, 0.678] | 0.556 [0.535, 0.574] | 0.434 [0.421, 0.448] | 0.523 [0.508, 0.538] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 132 | 123 | 212 | 281 |
| six-head small ResNet, SGD, MGDA | 162 | 93 | 197 | 296 |
| six-head small ResNet, SGD, MGDA-GN | 191 | 64 | 213 | 280 |
| six-head small ResNet, SGD, MGDA-LN | 201 | 54 | 261 | 232 |
| six-head small ResNet, SGD, MGDA-LGN | 177 | 78 | 220 | 273 |
| six-head small ResNet, SGD, SVD-PGA | 142 | 113 | 179 | 314 |
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 78 | 241 | 252 |
| six-head small ResNet, SGD, UPGrad | 168 | 87 | 219 | 274 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.543 [0.535, 0.551] | 0.516 [0.496, 0.531] | 0.553 [0.543, 0.562] | 0.284 [0.276, 0.292] | 0.367 [0.356, 0.376] |
| six-head small ResNet, SGD, MGDA | 0.667 [0.650, 0.684] | 0.633 [0.602, 0.664] | 0.679 [0.660, 0.699] | 0.405 [0.385, 0.425] | 0.494 [0.471, 0.516] |
| six-head small ResNet, SGD, MGDA-GN | 0.719 [0.708, 0.731] | 0.746 [0.711, 0.777] | 0.710 [0.699, 0.721] | 0.470 [0.456, 0.485] | 0.577 [0.558, 0.596] |
| six-head small ResNet, SGD, MGDA-LN | 0.645 [0.632, 0.658] | 0.785 [0.758, 0.812] | 0.597 [0.584, 0.612] | 0.402 [0.390, 0.414] | 0.532 [0.517, 0.547] |
| six-head small ResNet, SGD, MGDA-LGN | 0.659 [0.642, 0.677] | 0.691 [0.656, 0.727] | 0.648 [0.628, 0.667] | 0.404 [0.386, 0.423] | 0.510 [0.487, 0.532] |
| six-head small ResNet, SGD, SVD-PGA | 0.700 [0.689, 0.710] | 0.555 [0.531, 0.574] | 0.751 [0.739, 0.761] | 0.434 [0.419, 0.450] | 0.487 [0.470, 0.503] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.678 [0.667, 0.689] | 0.691 [0.668, 0.715] | 0.674 [0.662, 0.686] | 0.422 [0.410, 0.435] | 0.524 [0.510, 0.540] |
| six-head small ResNet, SGD, UPGrad | 0.555 [0.539, 0.571] | 0.656 [0.633, 0.676] | 0.520 [0.500, 0.540] | 0.321 [0.309, 0.332] | 0.431 [0.417, 0.445] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 132 | 124 | 332 | 410 |
| six-head small ResNet, SGD, MGDA | 162 | 94 | 238 | 504 |
| six-head small ResNet, SGD, MGDA-GN | 191 | 65 | 215 | 527 |
| six-head small ResNet, SGD, MGDA-LN | 201 | 55 | 299 | 443 |
| six-head small ResNet, SGD, MGDA-LGN | 177 | 79 | 261 | 481 |
| six-head small ResNet, SGD, SVD-PGA | 142 | 114 | 185 | 557 |
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 79 | 242 | 500 |
| six-head small ResNet, SGD, UPGrad | 168 | 88 | 356 | 386 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.562 [0.551, 0.574] | 0.516 [0.501, 0.532] | 0.643 [0.626, 0.659] | 0.718 [0.707, 0.729] | 0.601 [0.588, 0.614] |
| six-head small ResNet, SGD, MGDA | 0.635 [0.617, 0.653] | 0.579 [0.556, 0.603] | 0.734 [0.709, 0.759] | 0.794 [0.776, 0.811] | 0.670 [0.651, 0.689] |
| six-head small ResNet, SGD, MGDA-GN | 0.639 [0.624, 0.654] | 0.545 [0.526, 0.562] | 0.806 [0.781, 0.831] | 0.832 [0.814, 0.851] | 0.658 [0.642, 0.674] |
| six-head small ResNet, SGD, MGDA-LN | 0.626 [0.610, 0.642] | 0.526 [0.504, 0.546] | 0.803 [0.778, 0.828] | 0.825 [0.807, 0.844] | 0.642 [0.623, 0.660] |
| six-head small ResNet, SGD, MGDA-LGN | 0.670 [0.655, 0.686] | 0.686 [0.666, 0.705] | 0.643 [0.618, 0.668] | 0.772 [0.759, 0.786] | 0.727 [0.712, 0.741] |
| six-head small ResNet, SGD, SVD-PGA | 0.665 [0.652, 0.678] | 0.634 [0.617, 0.651] | 0.720 [0.698, 0.742] | 0.800 [0.787, 0.813] | 0.708 [0.694, 0.720] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.692 [0.678, 0.706] | 0.680 [0.661, 0.697] | 0.715 [0.693, 0.737] | 0.808 [0.795, 0.822] | 0.738 [0.725, 0.751] |
| six-head small ResNet, SGD, UPGrad | 0.659 [0.644, 0.674] | 0.571 [0.551, 0.592] | 0.814 [0.792, 0.837] | 0.845 [0.828, 0.862] | 0.682 [0.665, 0.698] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 329 | 308 | 129 | 232 |
| six-head small ResNet, SGD, MGDA | 369 | 268 | 96 | 265 |
| six-head small ResNet, SGD, MGDA-GN | 347 | 290 | 70 | 291 |
| six-head small ResNet, SGD, MGDA-LN | 335 | 302 | 71 | 290 |
| six-head small ResNet, SGD, MGDA-LGN | 437 | 200 | 129 | 232 |
| six-head small ResNet, SGD, SVD-PGA | 404 | 233 | 101 | 260 |
| six-head small ResNet, SGD, OSNMF-PGA | 433 | 204 | 103 | 258 |
| six-head small ResNet, SGD, UPGrad | 364 | 273 | 67 | 294 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.536 [0.527, 0.545] | 0.442 [0.432, 0.452] | 0.642 [0.625, 0.659] | 0.581 [0.568, 0.595] | 0.502 [0.492, 0.512] |
| six-head small ResNet, SGD, MGDA | 0.555 [0.535, 0.575] | 0.384 [0.354, 0.414] | 0.747 [0.722, 0.773] | 0.631 [0.601, 0.661] | 0.477 [0.447, 0.507] |
| six-head small ResNet, SGD, MGDA-GN | 0.539 [0.520, 0.556] | 0.283 [0.255, 0.311] | 0.827 [0.801, 0.852] | 0.647 [0.608, 0.687] | 0.394 [0.362, 0.424] |
| six-head small ResNet, SGD, MGDA-LN | 0.535 [0.516, 0.553] | 0.283 [0.255, 0.311] | 0.818 [0.793, 0.844] | 0.636 [0.596, 0.674] | 0.392 [0.360, 0.423] |
| six-head small ResNet, SGD, MGDA-LGN | 0.594 [0.575, 0.611] | 0.538 [0.513, 0.561] | 0.656 [0.628, 0.682] | 0.638 [0.616, 0.659] | 0.584 [0.563, 0.602] |
| six-head small ResNet, SGD, SVD-PGA | 0.574 [0.556, 0.590] | 0.427 [0.402, 0.452] | 0.739 [0.716, 0.761] | 0.648 [0.623, 0.670] | 0.514 [0.490, 0.538] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.604 [0.587, 0.622] | 0.490 [0.462, 0.518] | 0.733 [0.710, 0.756] | 0.674 [0.651, 0.696] | 0.567 [0.543, 0.590] |
| six-head small ResNet, SGD, UPGrad | 0.566 [0.545, 0.584] | 0.326 [0.295, 0.356] | 0.835 [0.812, 0.858] | 0.690 [0.652, 0.727] | 0.443 [0.408, 0.476] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 175 | 221 | 126 | 226 |
| six-head small ResNet, SGD, MGDA | 152 | 244 | 89 | 263 |
| six-head small ResNet, SGD, MGDA-GN | 112 | 284 | 61 | 291 |
| six-head small ResNet, SGD, MGDA-LN | 112 | 284 | 64 | 288 |
| six-head small ResNet, SGD, MGDA-LGN | 213 | 183 | 121 | 231 |
| six-head small ResNet, SGD, SVD-PGA | 169 | 227 | 92 | 260 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 202 | 94 | 258 |
| six-head small ResNet, SGD, UPGrad | 129 | 267 | 58 | 294 |
