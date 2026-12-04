# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.870 [0.860, 0.879] |
| six-head small ResNet, AdamW, MGDA | 0.797 [0.779, 0.814] |
| six-head small ResNet, AdamW, MGDA-GN | 0.808 [0.793, 0.823] |
| six-head small ResNet, AdamW, MGDA-LN | 0.789 [0.773, 0.805] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.828 [0.812, 0.843] |
| six-head small ResNet, AdamW, SVD-PGA | 0.751 [0.736, 0.765] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.772 [0.756, 0.787] |
| six-head small ResNet, AdamW, UPGrad | 0.905 [0.893, 0.917] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.907 | 0.862 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.784 | 0.942 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.988 | 0.797 |
| six-head small ResNet, AdamW, LS | Vidal | 0.800 | 0.913 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.883 | 0.826 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.640 | 0.894 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.936 | 0.903 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.728 | 0.617 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.762 | 0.787 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.928 | 0.826 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.976 | 0.782 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.564 | 0.855 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.847 | 0.747 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.620 | 0.987 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.988 | 0.742 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.700 | 0.771 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.855 | 0.800 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.792 | 0.971 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.940 | 0.845 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.724 | 0.721 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.706 | 0.792 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.696 | 0.935 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.984 | 0.621 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.616 | 0.790 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.794 | 0.956 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.760 | 0.731 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.916 | 0.676 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.616 | 0.798 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.976 | 1.000 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.884 | 0.819 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.960 | 0.984 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.800 | 0.826 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 225 | 0 | 21 | 2 |
| six-head small ResNet, AdamW, LS | Cab Franc | 3 | 196 | 35 | 16 |
| six-head small ResNet, AdamW, LS | Chardonnay | 1 | 1 | 247 | 1 |
| six-head small ResNet, AdamW, LS | Vidal | 32 | 11 | 7 | 200 |
| six-head small ResNet, AdamW, MGDA | Baco | 219 | 0 | 3 | 26 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 160 | 11 | 79 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 8 | 234 | 8 |
| six-head small ResNet, AdamW, MGDA | Vidal | 46 | 11 | 11 | 182 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 189 | 1 | 40 | 18 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 4 | 232 | 8 | 6 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 3 | 3 | 244 | 0 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 44 | 45 | 20 | 141 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 210 | 0 | 30 | 8 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 23 | 155 | 30 | 42 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0 | 1 | 247 | 2 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 48 | 1 | 26 | 175 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 212 | 0 | 18 | 18 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 198 | 13 | 39 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 1 | 1 | 235 | 13 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 52 | 5 | 12 | 181 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 175 | 0 | 54 | 19 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 9 | 174 | 47 | 20 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 1 | 1 | 246 | 2 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 36 | 11 | 49 | 154 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 197 | 0 | 38 | 13 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0 | 190 | 37 | 23 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0 | 18 | 229 | 3 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 9 | 52 | 35 | 154 |
| six-head small ResNet, AdamW, UPGrad | Baco | 242 | 0 | 0 | 6 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0 | 221 | 1 | 28 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0 | 2 | 240 | 8 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0 | 47 | 3 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.557 [0.548, 0.567] | 0.706 [0.690, 0.718] | 0.481 [0.469, 0.495] | 0.413 [0.405, 0.420] | 0.521 [0.512, 0.529] |
| six-head small ResNet, AdamW, MGDA | 0.626 [0.608, 0.644] | 0.510 [0.478, 0.541] | 0.686 [0.663, 0.708] | 0.456 [0.433, 0.480] | 0.481 [0.456, 0.505] |
| six-head small ResNet, AdamW, MGDA-GN | 0.572 [0.555, 0.588] | 0.678 [0.655, 0.702] | 0.517 [0.493, 0.540] | 0.421 [0.407, 0.435] | 0.520 [0.505, 0.535] |
| six-head small ResNet, AdamW, MGDA-LN | 0.611 [0.594, 0.627] | 0.608 [0.580, 0.631] | 0.613 [0.590, 0.633] | 0.448 [0.431, 0.466] | 0.516 [0.497, 0.534] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.548 [0.532, 0.563] | 0.639 [0.612, 0.667] | 0.501 [0.483, 0.519] | 0.399 [0.384, 0.412] | 0.491 [0.473, 0.508] |
| six-head small ResNet, AdamW, SVD-PGA | 0.595 [0.582, 0.608] | 0.686 [0.667, 0.710] | 0.548 [0.529, 0.564] | 0.440 [0.427, 0.452] | 0.536 [0.521, 0.550] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.619 [0.606, 0.632] | 0.639 [0.623, 0.655] | 0.609 [0.590, 0.627] | 0.458 [0.444, 0.471] | 0.534 [0.520, 0.546] |
| six-head small ResNet, AdamW, UPGrad | 0.640 [0.626, 0.655] | 0.761 [0.733, 0.784] | 0.578 [0.560, 0.594] | 0.483 [0.469, 0.496] | 0.591 [0.574, 0.606] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 180 | 75 | 256 | 237 |
| six-head small ResNet, AdamW, MGDA | 130 | 125 | 155 | 338 |
| six-head small ResNet, AdamW, MGDA-GN | 173 | 82 | 238 | 255 |
| six-head small ResNet, AdamW, MGDA-LN | 155 | 100 | 191 | 302 |
| six-head small ResNet, AdamW, MGDA-LGN | 163 | 92 | 246 | 247 |
| six-head small ResNet, AdamW, SVD-PGA | 175 | 80 | 223 | 270 |
| six-head small ResNet, AdamW, OSNMF-PGA | 163 | 92 | 193 | 300 |
| six-head small ResNet, AdamW, UPGrad | 194 | 61 | 208 | 285 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.626 [0.616, 0.636] | 0.703 [0.688, 0.715] | 0.600 [0.588, 0.613] | 0.377 [0.369, 0.386] | 0.491 [0.482, 0.500] |
| six-head small ResNet, AdamW, MGDA | 0.675 [0.658, 0.691] | 0.508 [0.477, 0.539] | 0.733 [0.713, 0.753] | 0.396 [0.372, 0.419] | 0.445 [0.419, 0.468] |
| six-head small ResNet, AdamW, MGDA-GN | 0.658 [0.643, 0.672] | 0.676 [0.652, 0.695] | 0.652 [0.633, 0.670] | 0.401 [0.387, 0.416] | 0.504 [0.488, 0.519] |
| six-head small ResNet, AdamW, MGDA-LN | 0.698 [0.685, 0.711] | 0.605 [0.578, 0.629] | 0.730 [0.714, 0.745] | 0.437 [0.419, 0.454] | 0.507 [0.488, 0.525] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.623 [0.610, 0.637] | 0.637 [0.609, 0.664] | 0.619 [0.604, 0.635] | 0.365 [0.351, 0.379] | 0.464 [0.447, 0.481] |
| six-head small ResNet, AdamW, SVD-PGA | 0.689 [0.678, 0.700] | 0.684 [0.660, 0.707] | 0.691 [0.678, 0.704] | 0.433 [0.421, 0.446] | 0.530 [0.515, 0.545] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.690 [0.678, 0.702] | 0.637 [0.617, 0.652] | 0.709 [0.693, 0.724] | 0.430 [0.416, 0.444] | 0.513 [0.499, 0.527] |
| six-head small ResNet, AdamW, UPGrad | 0.727 [0.715, 0.738] | 0.758 [0.730, 0.785] | 0.717 [0.705, 0.729] | 0.480 [0.466, 0.494] | 0.588 [0.571, 0.605] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 180 | 76 | 297 | 445 |
| six-head small ResNet, AdamW, MGDA | 130 | 126 | 198 | 544 |
| six-head small ResNet, AdamW, MGDA-GN | 173 | 83 | 258 | 484 |
| six-head small ResNet, AdamW, MGDA-LN | 155 | 101 | 200 | 542 |
| six-head small ResNet, AdamW, MGDA-LGN | 163 | 93 | 283 | 459 |
| six-head small ResNet, AdamW, SVD-PGA | 175 | 81 | 229 | 513 |
| six-head small ResNet, AdamW, OSNMF-PGA | 163 | 93 | 216 | 526 |
| six-head small ResNet, AdamW, UPGrad | 194 | 62 | 210 | 532 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.666 [0.651, 0.681] | 0.600 [0.581, 0.617] | 0.784 [0.762, 0.809] | 0.830 [0.815, 0.848] | 0.696 [0.681, 0.711] |
| six-head small ResNet, AdamW, MGDA | 0.612 [0.595, 0.630] | 0.527 [0.505, 0.549] | 0.762 [0.734, 0.789] | 0.796 [0.777, 0.817] | 0.635 [0.616, 0.655] |
| six-head small ResNet, AdamW, MGDA-GN | 0.675 [0.658, 0.692] | 0.655 [0.633, 0.677] | 0.712 [0.690, 0.734] | 0.800 [0.787, 0.814] | 0.720 [0.703, 0.737] |
| six-head small ResNet, AdamW, MGDA-LN | 0.632 [0.614, 0.648] | 0.543 [0.521, 0.564] | 0.789 [0.759, 0.820] | 0.820 [0.798, 0.842] | 0.653 [0.634, 0.671] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.704 [0.690, 0.718] | 0.725 [0.706, 0.743] | 0.668 [0.645, 0.690] | 0.794 [0.782, 0.807] | 0.758 [0.745, 0.770] |
| six-head small ResNet, AdamW, SVD-PGA | 0.655 [0.643, 0.667] | 0.612 [0.598, 0.626] | 0.731 [0.712, 0.751] | 0.801 [0.789, 0.813] | 0.694 [0.683, 0.705] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.659 [0.643, 0.674] | 0.650 [0.628, 0.670] | 0.676 [0.654, 0.701] | 0.780 [0.766, 0.793] | 0.709 [0.693, 0.725] |
| six-head small ResNet, AdamW, UPGrad | 0.677 [0.664, 0.689] | 0.648 [0.631, 0.664] | 0.729 [0.709, 0.751] | 0.808 [0.796, 0.821] | 0.720 [0.707, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 382 | 255 | 78 | 283 |
| six-head small ResNet, AdamW, MGDA | 336 | 301 | 86 | 275 |
| six-head small ResNet, AdamW, MGDA-GN | 417 | 220 | 104 | 257 |
| six-head small ResNet, AdamW, MGDA-LN | 346 | 291 | 76 | 285 |
| six-head small ResNet, AdamW, MGDA-LGN | 462 | 175 | 120 | 241 |
| six-head small ResNet, AdamW, SVD-PGA | 390 | 247 | 97 | 264 |
| six-head small ResNet, AdamW, OSNMF-PGA | 414 | 223 | 117 | 244 |
| six-head small ResNet, AdamW, UPGrad | 413 | 224 | 98 | 263 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.570 [0.549, 0.587] | 0.364 [0.333, 0.391] | 0.801 [0.778, 0.824] | 0.673 [0.641, 0.704] | 0.472 [0.441, 0.500] |
| six-head small ResNet, AdamW, MGDA | 0.524 [0.503, 0.544] | 0.301 [0.270, 0.333] | 0.776 [0.747, 0.801] | 0.601 [0.561, 0.639] | 0.401 [0.365, 0.435] |
| six-head small ResNet, AdamW, MGDA-GN | 0.603 [0.584, 0.622] | 0.495 [0.465, 0.523] | 0.724 [0.702, 0.747] | 0.669 [0.647, 0.691] | 0.569 [0.544, 0.593] |
| six-head small ResNet, AdamW, MGDA-LN | 0.532 [0.511, 0.553] | 0.285 [0.255, 0.316] | 0.810 [0.778, 0.841] | 0.628 [0.582, 0.674] | 0.392 [0.358, 0.427] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.624 [0.607, 0.643] | 0.571 [0.545, 0.598] | 0.685 [0.659, 0.710] | 0.671 [0.651, 0.691] | 0.617 [0.596, 0.638] |
| six-head small ResNet, AdamW, SVD-PGA | 0.557 [0.543, 0.572] | 0.386 [0.364, 0.409] | 0.750 [0.730, 0.770] | 0.635 [0.612, 0.657] | 0.480 [0.458, 0.502] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.578 [0.559, 0.598] | 0.477 [0.449, 0.508] | 0.690 [0.665, 0.716] | 0.634 [0.611, 0.659] | 0.545 [0.519, 0.570] |
| six-head small ResNet, AdamW, UPGrad | 0.584 [0.568, 0.600] | 0.439 [0.414, 0.465] | 0.747 [0.724, 0.770] | 0.662 [0.638, 0.684] | 0.528 [0.506, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 144 | 252 | 70 | 282 |
| six-head small ResNet, AdamW, MGDA | 119 | 277 | 79 | 273 |
| six-head small ResNet, AdamW, MGDA-GN | 196 | 200 | 97 | 255 |
| six-head small ResNet, AdamW, MGDA-LN | 113 | 283 | 67 | 285 |
| six-head small ResNet, AdamW, MGDA-LGN | 226 | 170 | 111 | 241 |
| six-head small ResNet, AdamW, SVD-PGA | 153 | 243 | 88 | 264 |
| six-head small ResNet, AdamW, OSNMF-PGA | 189 | 207 | 109 | 243 |
| six-head small ResNet, AdamW, UPGrad | 174 | 222 | 89 | 263 |
