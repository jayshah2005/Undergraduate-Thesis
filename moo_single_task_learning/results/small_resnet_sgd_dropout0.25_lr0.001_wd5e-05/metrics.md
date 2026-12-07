# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.906 [0.894, 0.918] |
| six-head small ResNet, SGD, MGDA | 0.853 [0.837, 0.868] |
| six-head small ResNet, SGD, MGDA-GN | 0.862 [0.847, 0.877] |
| six-head small ResNet, SGD, MGDA-LN | 0.858 [0.843, 0.873] |
| six-head small ResNet, SGD, MGDA-LGN | 0.881 [0.867, 0.894] |
| six-head small ResNet, SGD, SVD-PGA | 0.869 [0.854, 0.883] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.873 [0.858, 0.886] |
| six-head small ResNet, SGD, UPGrad | 0.889 [0.876, 0.901] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.976 | 0.972 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.860 | 0.850 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.972 | 0.980 |
| six-head small ResNet, SGD, LS | Vidal | 0.816 | 0.823 |
| six-head small ResNet, SGD, MGDA | Baco | 0.968 | 0.927 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.740 | 0.815 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.964 | 0.956 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.740 | 0.712 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.923 | 1.000 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.800 | 0.778 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.956 | 0.916 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.768 | 0.765 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.948 | 0.996 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.808 | 0.783 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.880 | 0.944 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.796 | 0.734 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.952 | 1.000 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.828 | 0.793 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.952 | 0.944 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.792 | 0.795 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.956 | 0.983 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.792 | 0.776 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.968 | 0.953 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.760 | 0.766 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.956 | 1.000 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.820 | 0.774 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.945 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.760 | 0.782 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.940 | 1.000 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.856 | 0.811 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.960 | 0.945 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.810 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 242 | 0 | 2 | 4 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 215 | 2 | 33 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 0 | 243 | 7 |
| six-head small ResNet, SGD, LS | Vidal | 7 | 38 | 1 | 204 |
| six-head small ResNet, SGD, MGDA | Baco | 240 | 0 | 0 | 8 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 185 | 6 | 59 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 1 | 241 | 8 |
| six-head small ResNet, SGD, MGDA | Vidal | 19 | 41 | 5 | 185 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 229 | 0 | 17 | 2 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 200 | 3 | 47 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 1 | 239 | 10 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0 | 56 | 2 | 192 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 235 | 1 | 10 | 2 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 202 | 3 | 45 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 5 | 220 | 25 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 1 | 50 | 0 | 199 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 236 | 0 | 11 | 1 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 207 | 3 | 40 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0 | 52 | 0 | 198 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 237 | 0 | 9 | 2 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 198 | 3 | 49 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 4 | 56 | 0 | 190 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 237 | 0 | 10 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 205 | 3 | 42 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 239 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 59 | 1 | 190 |
| six-head small ResNet, SGD, UPGrad | Baco | 233 | 0 | 9 | 6 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 214 | 5 | 31 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 240 | 10 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 50 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.575 [0.557, 0.592] | 0.710 [0.682, 0.737] | 0.505 [0.483, 0.529] | 0.426 [0.411, 0.441] | 0.532 [0.515, 0.550] |
| six-head small ResNet, SGD, MGDA | 0.580 [0.557, 0.603] | 0.467 [0.427, 0.506] | 0.639 [0.611, 0.667] | 0.401 [0.373, 0.428] | 0.431 [0.401, 0.462] |
| six-head small ResNet, SGD, MGDA-GN | 0.535 [0.513, 0.555] | 0.718 [0.682, 0.753] | 0.440 [0.416, 0.467] | 0.399 [0.382, 0.415] | 0.513 [0.491, 0.534] |
| six-head small ResNet, SGD, MGDA-LN | 0.586 [0.567, 0.604] | 0.773 [0.741, 0.804] | 0.489 [0.467, 0.513] | 0.439 [0.423, 0.454] | 0.560 [0.539, 0.579] |
| six-head small ResNet, SGD, MGDA-LGN | 0.551 [0.525, 0.578] | 0.612 [0.565, 0.659] | 0.519 [0.487, 0.552] | 0.397 [0.372, 0.422] | 0.481 [0.450, 0.512] |
| six-head small ResNet, SGD, SVD-PGA | 0.548 [0.527, 0.570] | 0.706 [0.671, 0.741] | 0.467 [0.440, 0.493] | 0.406 [0.389, 0.424] | 0.516 [0.494, 0.538] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.535 [0.513, 0.555] | 0.714 [0.678, 0.749] | 0.442 [0.416, 0.469] | 0.398 [0.382, 0.414] | 0.511 [0.490, 0.532] |
| six-head small ResNet, SGD, UPGrad | 0.591 [0.574, 0.607] | 0.769 [0.745, 0.792] | 0.499 [0.477, 0.521] | 0.442 [0.429, 0.456] | 0.562 [0.546, 0.577] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 181 | 74 | 244 | 249 |
| six-head small ResNet, SGD, MGDA | 119 | 136 | 178 | 315 |
| six-head small ResNet, SGD, MGDA-GN | 183 | 72 | 276 | 217 |
| six-head small ResNet, SGD, MGDA-LN | 197 | 58 | 252 | 241 |
| six-head small ResNet, SGD, MGDA-LGN | 156 | 99 | 237 | 256 |
| six-head small ResNet, SGD, SVD-PGA | 180 | 75 | 263 | 230 |
| six-head small ResNet, SGD, OSNMF-PGA | 182 | 73 | 275 | 218 |
| six-head small ResNet, SGD, UPGrad | 196 | 59 | 247 | 246 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.657 [0.641, 0.673] | 0.707 [0.680, 0.734] | 0.640 [0.621, 0.659] | 0.404 [0.388, 0.420] | 0.514 [0.496, 0.533] |
| six-head small ResNet, SGD, MGDA | 0.634 [0.616, 0.653] | 0.465 [0.426, 0.504] | 0.693 [0.673, 0.714] | 0.343 [0.320, 0.369] | 0.395 [0.365, 0.424] |
| six-head small ResNet, SGD, MGDA-GN | 0.604 [0.585, 0.622] | 0.715 [0.680, 0.750] | 0.566 [0.544, 0.588] | 0.362 [0.345, 0.379] | 0.481 [0.459, 0.502] |
| six-head small ResNet, SGD, MGDA-LN | 0.667 [0.651, 0.682] | 0.770 [0.734, 0.801] | 0.632 [0.615, 0.650] | 0.419 [0.404, 0.434] | 0.543 [0.522, 0.561] |
| six-head small ResNet, SGD, MGDA-LGN | 0.607 [0.585, 0.628] | 0.609 [0.562, 0.652] | 0.606 [0.582, 0.631] | 0.348 [0.325, 0.371] | 0.443 [0.413, 0.471] |
| six-head small ResNet, SGD, SVD-PGA | 0.614 [0.595, 0.633] | 0.703 [0.664, 0.738] | 0.584 [0.562, 0.605] | 0.368 [0.351, 0.386] | 0.483 [0.462, 0.505] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.600 [0.582, 0.618] | 0.711 [0.672, 0.746] | 0.562 [0.540, 0.584] | 0.359 [0.343, 0.375] | 0.477 [0.455, 0.497] |
| six-head small ResNet, SGD, UPGrad | 0.645 [0.629, 0.663] | 0.766 [0.742, 0.789] | 0.604 [0.584, 0.624] | 0.400 [0.386, 0.416] | 0.525 [0.509, 0.544] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 181 | 75 | 267 | 475 |
| six-head small ResNet, SGD, MGDA | 119 | 137 | 228 | 514 |
| six-head small ResNet, SGD, MGDA-GN | 183 | 73 | 322 | 420 |
| six-head small ResNet, SGD, MGDA-LN | 197 | 59 | 273 | 469 |
| six-head small ResNet, SGD, MGDA-LGN | 156 | 100 | 292 | 450 |
| six-head small ResNet, SGD, SVD-PGA | 180 | 76 | 309 | 433 |
| six-head small ResNet, SGD, OSNMF-PGA | 182 | 74 | 325 | 417 |
| six-head small ResNet, SGD, UPGrad | 196 | 60 | 294 | 448 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.683 [0.673, 0.693] | 0.651 [0.641, 0.663] | 0.740 [0.723, 0.756] | 0.815 [0.805, 0.826] | 0.724 [0.714, 0.733] |
| six-head small ResNet, SGD, MGDA | 0.663 [0.649, 0.676] | 0.617 [0.598, 0.634] | 0.745 [0.726, 0.765] | 0.810 [0.798, 0.822] | 0.701 [0.686, 0.714] |
| six-head small ResNet, SGD, MGDA-GN | 0.688 [0.676, 0.700] | 0.670 [0.655, 0.686] | 0.720 [0.701, 0.740] | 0.809 [0.797, 0.820] | 0.733 [0.721, 0.744] |
| six-head small ResNet, SGD, MGDA-LN | 0.686 [0.671, 0.701] | 0.695 [0.677, 0.714] | 0.670 [0.645, 0.695] | 0.788 [0.775, 0.802] | 0.739 [0.725, 0.753] |
| six-head small ResNet, SGD, MGDA-LGN | 0.700 [0.683, 0.717] | 0.662 [0.641, 0.684] | 0.767 [0.742, 0.792] | 0.834 [0.818, 0.850] | 0.738 [0.722, 0.755] |
| six-head small ResNet, SGD, SVD-PGA | 0.687 [0.670, 0.703] | 0.691 [0.669, 0.711] | 0.681 [0.657, 0.709] | 0.793 [0.779, 0.808] | 0.738 [0.723, 0.753] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.675 [0.659, 0.691] | 0.686 [0.667, 0.705] | 0.657 [0.629, 0.684] | 0.779 [0.764, 0.795] | 0.730 [0.715, 0.744] |
| six-head small ResNet, SGD, UPGrad | 0.656 [0.641, 0.670] | 0.673 [0.658, 0.689] | 0.626 [0.598, 0.654] | 0.761 [0.747, 0.774] | 0.714 [0.701, 0.727] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 415 | 222 | 94 | 267 |
| six-head small ResNet, SGD, MGDA | 393 | 244 | 92 | 269 |
| six-head small ResNet, SGD, MGDA-GN | 427 | 210 | 101 | 260 |
| six-head small ResNet, SGD, MGDA-LN | 443 | 194 | 119 | 242 |
| six-head small ResNet, SGD, MGDA-LGN | 422 | 215 | 84 | 277 |
| six-head small ResNet, SGD, SVD-PGA | 440 | 197 | 115 | 246 |
| six-head small ResNet, SGD, OSNMF-PGA | 437 | 200 | 124 | 237 |
| six-head small ResNet, SGD, UPGrad | 429 | 208 | 135 | 226 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.592 [0.579, 0.606] | 0.444 [0.427, 0.465] | 0.759 [0.741, 0.778] | 0.674 [0.656, 0.694] | 0.536 [0.518, 0.553] |
| six-head small ResNet, SGD, MGDA | 0.574 [0.557, 0.590] | 0.404 [0.379, 0.429] | 0.764 [0.744, 0.784] | 0.658 [0.635, 0.682] | 0.501 [0.476, 0.525] |
| six-head small ResNet, SGD, MGDA-GN | 0.602 [0.587, 0.618] | 0.480 [0.457, 0.503] | 0.739 [0.719, 0.759] | 0.674 [0.655, 0.694] | 0.560 [0.539, 0.580] |
| six-head small ResNet, SGD, MGDA-LN | 0.596 [0.575, 0.616] | 0.515 [0.485, 0.545] | 0.688 [0.659, 0.713] | 0.650 [0.626, 0.673] | 0.575 [0.548, 0.600] |
| six-head small ResNet, SGD, MGDA-LGN | 0.623 [0.602, 0.643] | 0.480 [0.449, 0.513] | 0.784 [0.756, 0.810] | 0.714 [0.685, 0.741] | 0.574 [0.544, 0.600] |
| six-head small ResNet, SGD, SVD-PGA | 0.603 [0.582, 0.623] | 0.523 [0.492, 0.553] | 0.693 [0.665, 0.719] | 0.657 [0.634, 0.680] | 0.582 [0.556, 0.607] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.588 [0.567, 0.608] | 0.513 [0.485, 0.540] | 0.673 [0.645, 0.702] | 0.638 [0.614, 0.662] | 0.569 [0.544, 0.592] |
| six-head small ResNet, SGD, UPGrad | 0.555 [0.535, 0.574] | 0.477 [0.452, 0.503] | 0.642 [0.616, 0.670] | 0.600 [0.577, 0.623] | 0.532 [0.509, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 176 | 220 | 85 | 267 |
| six-head small ResNet, SGD, MGDA | 160 | 236 | 83 | 269 |
| six-head small ResNet, SGD, MGDA-GN | 190 | 206 | 92 | 260 |
| six-head small ResNet, SGD, MGDA-LN | 204 | 192 | 110 | 242 |
| six-head small ResNet, SGD, MGDA-LGN | 190 | 206 | 76 | 276 |
| six-head small ResNet, SGD, SVD-PGA | 207 | 189 | 108 | 244 |
| six-head small ResNet, SGD, OSNMF-PGA | 203 | 193 | 115 | 237 |
| six-head small ResNet, SGD, UPGrad | 189 | 207 | 126 | 226 |
