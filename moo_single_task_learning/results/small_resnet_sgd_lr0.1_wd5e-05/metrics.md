# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.354 [0.344, 0.364] |
| six-head small ResNet, SGD, MGDA | 0.844 [0.825, 0.862] |
| six-head small ResNet, SGD, MGDA-LN | 0.867 [0.850, 0.884] |
| six-head small ResNet, SGD, MGDA-LGN | 0.855 [0.836, 0.873] |
| six-head small ResNet, SGD, SVD-PGA | 0.833 [0.818, 0.847] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.853 [0.837, 0.870] |
| six-head small ResNet, SGD, UPGrad | 0.879 [0.864, 0.893] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.690 | 0.390 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.520 | 0.343 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.200 | 0.282 |
| six-head small ResNet, SGD, LS | Vidal | 0.008 | 0.667 |
| six-head small ResNet, SGD, MGDA | Baco | 0.871 | 0.915 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.724 | 0.883 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.968 | 0.942 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.812 | 0.677 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.847 | 0.968 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.852 | 0.895 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.968 | 0.864 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.800 | 0.760 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.891 | 0.965 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.736 | 0.898 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.892 | 0.961 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.900 | 0.678 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.972 | 0.941 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.768 | 0.842 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.972 | 0.789 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.620 | 0.752 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.899 | 0.933 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.820 | 0.807 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.972 | 0.877 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.720 | 0.789 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.964 | 0.842 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.808 | 0.976 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.924 | 0.971 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.820 | 0.762 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 171 | 50 | 27 | 0 |
| six-head small ResNet, SGD, LS | Cab Franc | 69 | 130 | 50 | 1 |
| six-head small ResNet, SGD, LS | Chardonnay | 100 | 100 | 50 | 0 |
| six-head small ResNet, SGD, LS | Vidal | 99 | 99 | 50 | 2 |
| six-head small ResNet, SGD, MGDA | Baco | 216 | 0 | 0 | 32 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 181 | 10 | 59 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 2 | 242 | 6 |
| six-head small ResNet, SGD, MGDA | Vidal | 20 | 22 | 5 | 203 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 210 | 0 | 12 | 26 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 213 | 7 | 30 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 7 | 24 | 19 | 200 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 221 | 0 | 3 | 24 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 184 | 6 | 60 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 4 | 223 | 23 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 8 | 17 | 0 | 225 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 241 | 0 | 0 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 1 | 192 | 18 | 39 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 2 | 243 | 5 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 14 | 34 | 47 | 155 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 223 | 0 | 12 | 13 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 1 | 205 | 14 | 30 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 243 | 5 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 15 | 47 | 8 | 180 |
| six-head small ResNet, SGD, UPGrad | Baco | 239 | 0 | 5 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 3 | 202 | 2 | 43 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 1 | 1 | 231 | 17 |
| six-head small ResNet, SGD, UPGrad | Vidal | 41 | 4 | 0 | 205 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.536 [0.523, 0.549] | 0.514 [0.486, 0.541] | 0.548 [0.533, 0.562] | 0.370 [0.356, 0.384] | 0.430 [0.412, 0.448] |
| six-head small ResNet, SGD, MGDA | 0.656 [0.642, 0.671] | 0.518 [0.494, 0.541] | 0.728 [0.710, 0.748] | 0.496 [0.476, 0.517] | 0.507 [0.488, 0.526] |
| six-head small ResNet, SGD, MGDA-LN | 0.628 [0.614, 0.644] | 0.604 [0.573, 0.631] | 0.641 [0.623, 0.659] | 0.465 [0.448, 0.483] | 0.526 [0.505, 0.545] |
| six-head small ResNet, SGD, MGDA-LGN | 0.563 [0.545, 0.579] | 0.871 [0.843, 0.894] | 0.404 [0.383, 0.424] | 0.430 [0.418, 0.441] | 0.576 [0.560, 0.589] |
| six-head small ResNet, SGD, SVD-PGA | 0.598 [0.580, 0.615] | 0.690 [0.659, 0.722] | 0.550 [0.529, 0.568] | 0.442 [0.426, 0.458] | 0.539 [0.519, 0.558] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.584 [0.568, 0.599] | 0.635 [0.608, 0.659] | 0.558 [0.540, 0.576] | 0.426 [0.412, 0.440] | 0.510 [0.493, 0.526] |
| six-head small ResNet, SGD, UPGrad | 0.623 [0.612, 0.632] | 0.635 [0.620, 0.647] | 0.617 [0.604, 0.629] | 0.462 [0.451, 0.471] | 0.535 [0.523, 0.544] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 131 | 124 | 223 | 270 |
| six-head small ResNet, SGD, MGDA | 132 | 123 | 134 | 359 |
| six-head small ResNet, SGD, MGDA-LN | 154 | 101 | 177 | 316 |
| six-head small ResNet, SGD, MGDA-LGN | 222 | 33 | 294 | 199 |
| six-head small ResNet, SGD, SVD-PGA | 176 | 79 | 222 | 271 |
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 93 | 218 | 275 |
| six-head small ResNet, SGD, UPGrad | 162 | 93 | 189 | 304 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.548 [0.537, 0.558] | 0.512 [0.484, 0.539] | 0.561 [0.550, 0.571] | 0.287 [0.275, 0.298] | 0.367 [0.351, 0.384] |
| six-head small ResNet, SGD, MGDA | 0.676 [0.661, 0.690] | 0.516 [0.492, 0.535] | 0.732 [0.714, 0.749] | 0.399 [0.379, 0.418] | 0.450 [0.430, 0.468] |
| six-head small ResNet, SGD, MGDA-LN | 0.695 [0.681, 0.709] | 0.602 [0.574, 0.629] | 0.728 [0.710, 0.744] | 0.433 [0.414, 0.452] | 0.503 [0.482, 0.523] |
| six-head small ResNet, SGD, MGDA-LGN | 0.597 [0.580, 0.614] | 0.871 [0.844, 0.895] | 0.503 [0.482, 0.524] | 0.377 [0.365, 0.388] | 0.526 [0.511, 0.541] |
| six-head small ResNet, SGD, SVD-PGA | 0.696 [0.683, 0.708] | 0.688 [0.652, 0.719] | 0.699 [0.686, 0.713] | 0.441 [0.425, 0.457] | 0.537 [0.518, 0.558] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.644 [0.631, 0.657] | 0.633 [0.605, 0.656] | 0.648 [0.635, 0.663] | 0.383 [0.370, 0.397] | 0.477 [0.461, 0.493] |
| six-head small ResNet, SGD, UPGrad | 0.617 [0.603, 0.631] | 0.633 [0.617, 0.645] | 0.612 [0.593, 0.629] | 0.360 [0.348, 0.372] | 0.459 [0.447, 0.470] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 131 | 125 | 326 | 416 |
| six-head small ResNet, SGD, MGDA | 132 | 124 | 199 | 543 |
| six-head small ResNet, SGD, MGDA-LN | 154 | 102 | 202 | 540 |
| six-head small ResNet, SGD, MGDA-LGN | 223 | 33 | 369 | 373 |
| six-head small ResNet, SGD, SVD-PGA | 176 | 80 | 223 | 519 |
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 94 | 261 | 481 |
| six-head small ResNet, SGD, UPGrad | 162 | 94 | 288 | 454 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.533 [0.523, 0.544] | 0.491 [0.476, 0.507] | 0.607 [0.604, 0.612] | 0.688 [0.681, 0.695] | 0.573 [0.561, 0.587] |
| six-head small ResNet, SGD, MGDA | 0.662 [0.643, 0.680] | 0.689 [0.667, 0.710] | 0.615 [0.582, 0.648] | 0.760 [0.743, 0.777] | 0.723 [0.706, 0.738] |
| six-head small ResNet, SGD, MGDA-LN | 0.649 [0.632, 0.666] | 0.593 [0.571, 0.615] | 0.748 [0.723, 0.773] | 0.806 [0.789, 0.822] | 0.684 [0.665, 0.701] |
| six-head small ResNet, SGD, MGDA-LGN | 0.642 [0.627, 0.658] | 0.578 [0.556, 0.598] | 0.756 [0.731, 0.781] | 0.807 [0.790, 0.824] | 0.673 [0.656, 0.690] |
| six-head small ResNet, SGD, SVD-PGA | 0.651 [0.637, 0.665] | 0.601 [0.584, 0.619] | 0.740 [0.717, 0.762] | 0.803 [0.790, 0.817] | 0.688 [0.673, 0.702] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.649 [0.637, 0.661] | 0.593 [0.579, 0.608] | 0.748 [0.729, 0.767] | 0.806 [0.794, 0.818] | 0.684 [0.671, 0.695] |
| six-head small ResNet, SGD, UPGrad | 0.657 [0.643, 0.670] | 0.617 [0.600, 0.633] | 0.729 [0.704, 0.751] | 0.800 [0.786, 0.814] | 0.697 [0.683, 0.710] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 313 | 324 | 142 | 219 |
| six-head small ResNet, SGD, MGDA | 439 | 198 | 139 | 222 |
| six-head small ResNet, SGD, MGDA-LN | 378 | 259 | 91 | 270 |
| six-head small ResNet, SGD, MGDA-LGN | 368 | 269 | 88 | 273 |
| six-head small ResNet, SGD, SVD-PGA | 383 | 254 | 94 | 267 |
| six-head small ResNet, SGD, OSNMF-PGA | 378 | 259 | 91 | 270 |
| six-head small ResNet, SGD, UPGrad | 393 | 244 | 98 | 263 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.508 [0.505, 0.512] | 0.417 [0.412, 0.424] | 0.611 [0.611, 0.611] | 0.546 [0.543, 0.551] | 0.473 [0.468, 0.479] |
| six-head small ResNet, SGD, MGDA | 0.579 [0.556, 0.602] | 0.540 [0.513, 0.568] | 0.622 [0.585, 0.659] | 0.617 [0.592, 0.643] | 0.576 [0.552, 0.600] |
| six-head small ResNet, SGD, MGDA-LN | 0.564 [0.543, 0.584] | 0.384 [0.351, 0.414] | 0.767 [0.741, 0.793] | 0.650 [0.617, 0.680] | 0.483 [0.451, 0.512] |
| six-head small ResNet, SGD, MGDA-LGN | 0.563 [0.544, 0.582] | 0.374 [0.348, 0.402] | 0.776 [0.750, 0.801] | 0.652 [0.621, 0.682] | 0.475 [0.448, 0.502] |
| six-head small ResNet, SGD, SVD-PGA | 0.563 [0.547, 0.579] | 0.391 [0.366, 0.414] | 0.756 [0.733, 0.778] | 0.643 [0.618, 0.668] | 0.487 [0.463, 0.509] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.559 [0.547, 0.572] | 0.376 [0.359, 0.396] | 0.764 [0.747, 0.784] | 0.642 [0.622, 0.664] | 0.475 [0.456, 0.494] |
| six-head small ResNet, SGD, UPGrad | 0.568 [0.552, 0.586] | 0.412 [0.389, 0.434] | 0.744 [0.719, 0.767] | 0.644 [0.619, 0.669] | 0.502 [0.480, 0.524] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 165 | 231 | 137 | 215 |
| six-head small ResNet, SGD, MGDA | 214 | 182 | 133 | 219 |
| six-head small ResNet, SGD, MGDA-LN | 152 | 244 | 82 | 270 |
| six-head small ResNet, SGD, MGDA-LGN | 148 | 248 | 79 | 273 |
| six-head small ResNet, SGD, SVD-PGA | 155 | 241 | 86 | 266 |
| six-head small ResNet, SGD, OSNMF-PGA | 149 | 247 | 83 | 269 |
| six-head small ResNet, SGD, UPGrad | 163 | 233 | 90 | 262 |
