# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.903 [0.891, 0.915] |
| six-head small ResNet, SGD, MGDA | 0.861 [0.845, 0.875] |
| six-head small ResNet, SGD, MGDA-GN | 0.860 [0.845, 0.874] |
| six-head small ResNet, SGD, MGDA-LN | 0.860 [0.844, 0.875] |
| six-head small ResNet, SGD, MGDA-LGN | 0.882 [0.867, 0.895] |
| six-head small ResNet, SGD, SVD-PGA | 0.872 [0.857, 0.886] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.877 [0.863, 0.891] |
| six-head small ResNet, SGD, UPGrad | 0.907 [0.896, 0.917] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.907 | 0.953 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.916 | 0.861 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.988 | 0.901 |
| six-head small ResNet, SGD, LS | Vidal | 0.800 | 0.901 |
| six-head small ResNet, SGD, MGDA | Baco | 0.984 | 0.931 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.736 | 0.821 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.964 | 0.964 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.760 | 0.725 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.923 | 1.000 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.828 | 0.764 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.952 | 0.908 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.736 | 0.780 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.984 | 0.984 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.804 | 0.739 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.972 | 0.949 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.680 | 0.766 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.952 | 1.000 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.848 | 0.791 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.952 | 0.941 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.776 | 0.805 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.956 | 1.000 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.800 | 0.794 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.944 | 0.940 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.788 | 0.764 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.972 | 1.000 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.812 | 0.790 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.948 | 0.952 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.776 | 0.773 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.996 | 1.000 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.880 | 0.815 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.960 | 0.968 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.792 | 0.850 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 225 | 0 | 21 | 2 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 229 | 3 | 18 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 1 | 247 | 2 |
| six-head small ResNet, SGD, LS | Vidal | 11 | 36 | 3 | 200 |
| six-head small ResNet, SGD, MGDA | Baco | 244 | 0 | 0 | 4 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 184 | 6 | 60 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 1 | 241 | 8 |
| six-head small ResNet, SGD, MGDA | Vidal | 18 | 39 | 3 | 190 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 229 | 0 | 17 | 2 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 207 | 3 | 40 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0 | 62 | 4 | 184 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 244 | 0 | 2 | 2 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 201 | 6 | 43 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 4 | 71 | 5 | 170 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 236 | 0 | 11 | 1 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 212 | 2 | 36 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0 | 54 | 2 | 194 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 237 | 0 | 9 | 2 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 200 | 3 | 47 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 2 | 236 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0 | 50 | 3 | 197 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 241 | 0 | 6 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 203 | 3 | 44 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 237 | 12 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 53 | 3 | 194 |
| six-head small ResNet, SGD, UPGrad | Baco | 247 | 0 | 1 | 0 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 220 | 5 | 25 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 240 | 10 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 50 | 2 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.614 [0.599, 0.627] | 0.659 [0.643, 0.675] | 0.590 [0.570, 0.611] | 0.454 [0.441, 0.467] | 0.538 [0.524, 0.550] |
| six-head small ResNet, SGD, MGDA | 0.631 [0.610, 0.652] | 0.490 [0.451, 0.529] | 0.704 [0.677, 0.730] | 0.461 [0.433, 0.490] | 0.475 [0.445, 0.505] |
| six-head small ResNet, SGD, MGDA-GN | 0.529 [0.509, 0.549] | 0.725 [0.690, 0.761] | 0.428 [0.404, 0.450] | 0.396 [0.380, 0.412] | 0.512 [0.490, 0.534] |
| six-head small ResNet, SGD, MGDA-LN | 0.650 [0.630, 0.670] | 0.690 [0.647, 0.729] | 0.629 [0.606, 0.651] | 0.490 [0.469, 0.511] | 0.573 [0.547, 0.599] |
| six-head small ResNet, SGD, MGDA-LGN | 0.540 [0.519, 0.561] | 0.706 [0.667, 0.741] | 0.454 [0.428, 0.481] | 0.401 [0.383, 0.419] | 0.511 [0.488, 0.534] |
| six-head small ResNet, SGD, SVD-PGA | 0.547 [0.527, 0.568] | 0.741 [0.706, 0.776] | 0.446 [0.420, 0.473] | 0.409 [0.393, 0.425] | 0.527 [0.506, 0.548] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.532 [0.512, 0.553] | 0.722 [0.686, 0.757] | 0.434 [0.410, 0.460] | 0.397 [0.381, 0.413] | 0.513 [0.491, 0.533] |
| six-head small ResNet, SGD, UPGrad | 0.567 [0.548, 0.586] | 0.718 [0.690, 0.745] | 0.489 [0.465, 0.513] | 0.421 [0.406, 0.436] | 0.530 [0.513, 0.549] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 168 | 87 | 202 | 291 |
| six-head small ResNet, SGD, MGDA | 125 | 130 | 146 | 347 |
| six-head small ResNet, SGD, MGDA-GN | 185 | 70 | 282 | 211 |
| six-head small ResNet, SGD, MGDA-LN | 176 | 79 | 183 | 310 |
| six-head small ResNet, SGD, MGDA-LGN | 180 | 75 | 269 | 224 |
| six-head small ResNet, SGD, SVD-PGA | 189 | 66 | 273 | 220 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 71 | 279 | 214 |
| six-head small ResNet, SGD, UPGrad | 183 | 72 | 252 | 241 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.658 [0.644, 0.672] | 0.656 [0.641, 0.672] | 0.659 [0.642, 0.677] | 0.399 [0.386, 0.413] | 0.496 [0.483, 0.510] |
| six-head small ResNet, SGD, MGDA | 0.707 [0.689, 0.724] | 0.488 [0.449, 0.527] | 0.783 [0.764, 0.802] | 0.437 [0.408, 0.466] | 0.461 [0.431, 0.493] |
| six-head small ResNet, SGD, MGDA-GN | 0.597 [0.579, 0.615] | 0.723 [0.688, 0.758] | 0.554 [0.534, 0.575] | 0.359 [0.343, 0.374] | 0.479 [0.458, 0.499] |
| six-head small ResNet, SGD, MGDA-LN | 0.710 [0.693, 0.726] | 0.688 [0.645, 0.727] | 0.718 [0.701, 0.737] | 0.457 [0.436, 0.478] | 0.549 [0.523, 0.575] |
| six-head small ResNet, SGD, MGDA-LGN | 0.575 [0.555, 0.595] | 0.703 [0.664, 0.738] | 0.531 [0.508, 0.555] | 0.341 [0.324, 0.358] | 0.459 [0.437, 0.481] |
| six-head small ResNet, SGD, SVD-PGA | 0.615 [0.597, 0.632] | 0.738 [0.703, 0.773] | 0.573 [0.553, 0.593] | 0.374 [0.358, 0.389] | 0.496 [0.475, 0.516] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.600 [0.582, 0.619] | 0.719 [0.684, 0.754] | 0.559 [0.539, 0.581] | 0.360 [0.344, 0.376] | 0.480 [0.459, 0.500] |
| six-head small ResNet, SGD, UPGrad | 0.644 [0.627, 0.660] | 0.715 [0.688, 0.742] | 0.620 [0.598, 0.640] | 0.394 [0.378, 0.409] | 0.508 [0.489, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 168 | 88 | 253 | 489 |
| six-head small ResNet, SGD, MGDA | 125 | 131 | 161 | 581 |
| six-head small ResNet, SGD, MGDA-GN | 185 | 71 | 331 | 411 |
| six-head small ResNet, SGD, MGDA-LN | 176 | 80 | 209 | 533 |
| six-head small ResNet, SGD, MGDA-LGN | 180 | 76 | 348 | 394 |
| six-head small ResNet, SGD, SVD-PGA | 189 | 67 | 317 | 425 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 72 | 327 | 415 |
| six-head small ResNet, SGD, UPGrad | 183 | 73 | 282 | 460 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.654 [0.637, 0.671] | 0.611 [0.587, 0.633] | 0.731 [0.704, 0.759] | 0.800 [0.784, 0.817] | 0.693 [0.675, 0.710] |
| six-head small ResNet, SGD, MGDA | 0.670 [0.657, 0.683] | 0.636 [0.619, 0.653] | 0.731 [0.709, 0.753] | 0.807 [0.793, 0.820] | 0.711 [0.698, 0.724] |
| six-head small ResNet, SGD, MGDA-GN | 0.689 [0.677, 0.702] | 0.672 [0.656, 0.688] | 0.720 [0.701, 0.740] | 0.809 [0.798, 0.820] | 0.734 [0.722, 0.746] |
| six-head small ResNet, SGD, MGDA-LN | 0.692 [0.678, 0.705] | 0.686 [0.669, 0.703] | 0.704 [0.681, 0.726] | 0.803 [0.791, 0.816] | 0.740 [0.727, 0.753] |
| six-head small ResNet, SGD, MGDA-LGN | 0.694 [0.678, 0.710] | 0.691 [0.670, 0.711] | 0.701 [0.673, 0.729] | 0.803 [0.788, 0.819] | 0.743 [0.727, 0.757] |
| six-head small ResNet, SGD, SVD-PGA | 0.679 [0.664, 0.694] | 0.662 [0.644, 0.681] | 0.709 [0.684, 0.734] | 0.801 [0.787, 0.816] | 0.725 [0.710, 0.739] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.673 [0.657, 0.688] | 0.681 [0.661, 0.700] | 0.659 [0.629, 0.687] | 0.779 [0.764, 0.795] | 0.727 [0.712, 0.741] |
| six-head small ResNet, SGD, UPGrad | 0.656 [0.641, 0.670] | 0.584 [0.564, 0.601] | 0.784 [0.762, 0.806] | 0.827 [0.812, 0.843] | 0.684 [0.669, 0.699] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 389 | 248 | 97 | 264 |
| six-head small ResNet, SGD, MGDA | 405 | 232 | 97 | 264 |
| six-head small ResNet, SGD, MGDA-GN | 428 | 209 | 101 | 260 |
| six-head small ResNet, SGD, MGDA-LN | 437 | 200 | 107 | 254 |
| six-head small ResNet, SGD, MGDA-LGN | 440 | 197 | 108 | 253 |
| six-head small ResNet, SGD, SVD-PGA | 422 | 215 | 105 | 256 |
| six-head small ResNet, SGD, OSNMF-PGA | 434 | 203 | 123 | 238 |
| six-head small ResNet, SGD, UPGrad | 372 | 265 | 78 | 283 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.564 [0.543, 0.586] | 0.404 [0.371, 0.437] | 0.744 [0.716, 0.773] | 0.640 [0.609, 0.669] | 0.495 [0.465, 0.525] |
| six-head small ResNet, SGD, MGDA | 0.583 [0.567, 0.599] | 0.434 [0.412, 0.457] | 0.750 [0.727, 0.773] | 0.662 [0.638, 0.685] | 0.524 [0.502, 0.545] |
| six-head small ResNet, SGD, MGDA-GN | 0.604 [0.590, 0.620] | 0.485 [0.462, 0.508] | 0.739 [0.719, 0.759] | 0.676 [0.657, 0.696] | 0.565 [0.544, 0.584] |
| six-head small ResNet, SGD, MGDA-LN | 0.614 [0.596, 0.630] | 0.520 [0.497, 0.545] | 0.719 [0.696, 0.741] | 0.675 [0.656, 0.696] | 0.588 [0.567, 0.609] |
| six-head small ResNet, SGD, MGDA-LGN | 0.615 [0.596, 0.635] | 0.525 [0.497, 0.556] | 0.716 [0.690, 0.744] | 0.675 [0.653, 0.700] | 0.591 [0.567, 0.615] |
| six-head small ResNet, SGD, SVD-PGA | 0.591 [0.572, 0.610] | 0.472 [0.442, 0.503] | 0.724 [0.699, 0.747] | 0.658 [0.635, 0.683] | 0.550 [0.525, 0.576] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.587 [0.567, 0.607] | 0.508 [0.480, 0.535] | 0.676 [0.648, 0.705] | 0.638 [0.613, 0.662] | 0.565 [0.542, 0.588] |
| six-head small ResNet, SGD, UPGrad | 0.570 [0.552, 0.587] | 0.361 [0.333, 0.389] | 0.804 [0.781, 0.827] | 0.675 [0.645, 0.705] | 0.470 [0.443, 0.498] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 160 | 236 | 90 | 262 |
| six-head small ResNet, SGD, MGDA | 172 | 224 | 88 | 264 |
| six-head small ResNet, SGD, MGDA-GN | 192 | 204 | 92 | 260 |
| six-head small ResNet, SGD, MGDA-LN | 206 | 190 | 99 | 253 |
| six-head small ResNet, SGD, MGDA-LGN | 208 | 188 | 100 | 252 |
| six-head small ResNet, SGD, SVD-PGA | 187 | 209 | 97 | 255 |
| six-head small ResNet, SGD, OSNMF-PGA | 201 | 195 | 114 | 238 |
| six-head small ResNet, SGD, UPGrad | 143 | 253 | 69 | 283 |
