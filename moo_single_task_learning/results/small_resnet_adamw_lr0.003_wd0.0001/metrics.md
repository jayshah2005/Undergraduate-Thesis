# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.870 [0.860, 0.879] |
| six-head small ResNet, AdamW, MGDA | 0.797 [0.779, 0.814] |
| six-head small ResNet, AdamW, MGDA-GN | 0.808 [0.793, 0.823] |
| six-head small ResNet, AdamW, MGDA-LN | 0.789 [0.773, 0.805] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.812 [0.796, 0.827] |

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
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.806 | 0.791 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.788 | 0.966 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.940 | 0.830 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.712 | 0.690 |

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
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 200 | 0 | 20 | 28 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 197 | 14 | 39 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 1 | 1 | 235 | 13 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 52 | 6 | 14 | 178 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.557 [0.548, 0.567] | 0.706 [0.690, 0.718] | 0.481 [0.469, 0.495] | 0.413 [0.405, 0.420] | 0.521 [0.512, 0.529] |
| six-head small ResNet, AdamW, MGDA | 0.626 [0.608, 0.644] | 0.510 [0.478, 0.541] | 0.686 [0.663, 0.708] | 0.456 [0.433, 0.480] | 0.481 [0.456, 0.505] |
| six-head small ResNet, AdamW, MGDA-GN | 0.572 [0.555, 0.588] | 0.678 [0.655, 0.702] | 0.517 [0.493, 0.540] | 0.421 [0.407, 0.435] | 0.520 [0.505, 0.535] |
| six-head small ResNet, AdamW, MGDA-LN | 0.611 [0.594, 0.627] | 0.608 [0.580, 0.631] | 0.613 [0.590, 0.633] | 0.448 [0.431, 0.466] | 0.516 [0.497, 0.534] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.533 [0.517, 0.549] | 0.678 [0.647, 0.706] | 0.458 [0.438, 0.477] | 0.393 [0.379, 0.407] | 0.498 [0.479, 0.516] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 180 | 75 | 256 | 237 |
| six-head small ResNet, AdamW, MGDA | 130 | 125 | 155 | 338 |
| six-head small ResNet, AdamW, MGDA-GN | 173 | 82 | 238 | 255 |
| six-head small ResNet, AdamW, MGDA-LN | 155 | 100 | 191 | 302 |
| six-head small ResNet, AdamW, MGDA-LGN | 173 | 82 | 267 | 226 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.626 [0.616, 0.636] | 0.703 [0.688, 0.715] | 0.600 [0.588, 0.613] | 0.377 [0.369, 0.386] | 0.491 [0.482, 0.500] |
| six-head small ResNet, AdamW, MGDA | 0.675 [0.658, 0.691] | 0.508 [0.477, 0.539] | 0.733 [0.713, 0.753] | 0.396 [0.372, 0.419] | 0.445 [0.419, 0.468] |
| six-head small ResNet, AdamW, MGDA-GN | 0.658 [0.643, 0.672] | 0.676 [0.652, 0.695] | 0.652 [0.633, 0.670] | 0.401 [0.387, 0.416] | 0.504 [0.488, 0.519] |
| six-head small ResNet, AdamW, MGDA-LN | 0.698 [0.685, 0.711] | 0.605 [0.578, 0.629] | 0.730 [0.714, 0.745] | 0.437 [0.419, 0.454] | 0.507 [0.488, 0.525] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.610 [0.594, 0.625] | 0.676 [0.645, 0.703] | 0.588 [0.570, 0.605] | 0.361 [0.346, 0.375] | 0.471 [0.452, 0.488] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 180 | 76 | 297 | 445 |
| six-head small ResNet, AdamW, MGDA | 130 | 126 | 198 | 544 |
| six-head small ResNet, AdamW, MGDA-GN | 173 | 83 | 258 | 484 |
| six-head small ResNet, AdamW, MGDA-LN | 155 | 101 | 200 | 542 |
| six-head small ResNet, AdamW, MGDA-LGN | 173 | 83 | 306 | 436 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.666 [0.651, 0.681] | 0.600 [0.581, 0.617] | 0.784 [0.762, 0.809] | 0.830 [0.815, 0.848] | 0.696 [0.681, 0.711] |
| six-head small ResNet, AdamW, MGDA | 0.612 [0.595, 0.630] | 0.527 [0.505, 0.549] | 0.762 [0.734, 0.789] | 0.796 [0.777, 0.817] | 0.635 [0.616, 0.655] |
| six-head small ResNet, AdamW, MGDA-GN | 0.675 [0.658, 0.692] | 0.655 [0.633, 0.677] | 0.712 [0.690, 0.734] | 0.800 [0.787, 0.814] | 0.720 [0.703, 0.737] |
| six-head small ResNet, AdamW, MGDA-LN | 0.632 [0.614, 0.648] | 0.543 [0.521, 0.564] | 0.789 [0.759, 0.820] | 0.820 [0.798, 0.842] | 0.653 [0.634, 0.671] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.704 [0.690, 0.718] | 0.735 [0.717, 0.752] | 0.651 [0.629, 0.673] | 0.788 [0.776, 0.800] | 0.760 [0.748, 0.773] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 382 | 255 | 78 | 283 |
| six-head small ResNet, AdamW, MGDA | 336 | 301 | 86 | 275 |
| six-head small ResNet, AdamW, MGDA-GN | 417 | 220 | 104 | 257 |
| six-head small ResNet, AdamW, MGDA-LN | 346 | 291 | 76 | 285 |
| six-head small ResNet, AdamW, MGDA-LGN | 468 | 169 | 126 | 235 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.570 [0.549, 0.587] | 0.364 [0.333, 0.391] | 0.801 [0.778, 0.824] | 0.673 [0.641, 0.704] | 0.472 [0.441, 0.500] |
| six-head small ResNet, AdamW, MGDA | 0.524 [0.503, 0.544] | 0.301 [0.270, 0.333] | 0.776 [0.747, 0.801] | 0.601 [0.561, 0.639] | 0.401 [0.365, 0.435] |
| six-head small ResNet, AdamW, MGDA-GN | 0.603 [0.584, 0.622] | 0.495 [0.465, 0.523] | 0.724 [0.702, 0.747] | 0.669 [0.647, 0.691] | 0.569 [0.544, 0.593] |
| six-head small ResNet, AdamW, MGDA-LN | 0.532 [0.511, 0.553] | 0.285 [0.255, 0.316] | 0.810 [0.778, 0.841] | 0.628 [0.582, 0.674] | 0.392 [0.358, 0.427] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.627 [0.610, 0.644] | 0.591 [0.566, 0.619] | 0.668 [0.642, 0.693] | 0.667 [0.648, 0.685] | 0.627 [0.607, 0.647] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 144 | 252 | 70 | 282 |
| six-head small ResNet, AdamW, MGDA | 119 | 277 | 79 | 273 |
| six-head small ResNet, AdamW, MGDA-GN | 196 | 200 | 97 | 255 |
| six-head small ResNet, AdamW, MGDA-LN | 113 | 283 | 67 | 285 |
| six-head small ResNet, AdamW, MGDA-LGN | 234 | 162 | 117 | 235 |
