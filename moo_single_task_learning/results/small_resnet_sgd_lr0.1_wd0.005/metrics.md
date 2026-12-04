# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 0.797 [0.780, 0.814] |
| six-head small ResNet, SGD, SVD-PGA | 0.777 [0.759, 0.795] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.773 [0.755, 0.790] |
| six-head small ResNet, SGD, UPGrad | 0.780 [0.759, 0.801] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.972 | 0.846 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.564 | 0.892 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.968 | 0.837 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.684 | 0.643 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.944 | 0.830 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.716 | 0.755 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.928 | 0.903 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.520 | 0.586 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.940 | 0.896 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.724 | 0.668 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.920 | 0.939 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.508 | 0.572 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.875 | 0.825 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.656 | 0.896 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.972 | 0.774 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.616 | 0.647 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | Baco | 241 | 0 | 5 | 2 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 141 | 24 | 85 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 242 | 8 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 44 | 17 | 18 | 171 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 234 | 0 | 2 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 2 | 179 | 1 | 68 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 6 | 232 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 46 | 52 | 22 | 130 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 233 | 0 | 0 | 15 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 181 | 6 | 63 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 1 | 2 | 230 | 17 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 26 | 88 | 9 | 127 |
| six-head small ResNet, SGD, UPGrad | Baco | 217 | 0 | 0 | 31 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 164 | 40 | 46 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 243 | 7 |
| six-head small ResNet, SGD, UPGrad | Vidal | 46 | 19 | 31 | 154 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 0.628 [0.611, 0.646] | 0.576 [0.545, 0.608] | 0.655 [0.633, 0.677] | 0.464 [0.443, 0.484] | 0.514 [0.491, 0.536] |
| six-head small ResNet, SGD, SVD-PGA | 0.580 [0.568, 0.592] | 0.651 [0.631, 0.671] | 0.544 [0.527, 0.560] | 0.425 [0.413, 0.436] | 0.514 [0.500, 0.527] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.567 [0.551, 0.584] | 0.698 [0.671, 0.725] | 0.499 [0.477, 0.521] | 0.419 [0.405, 0.434] | 0.524 [0.507, 0.541] |
| six-head small ResNet, SGD, UPGrad | 0.555 [0.540, 0.571] | 0.651 [0.624, 0.675] | 0.505 [0.487, 0.525] | 0.405 [0.392, 0.418] | 0.499 [0.483, 0.515] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 147 | 108 | 170 | 323 |
| six-head small ResNet, SGD, SVD-PGA | 166 | 89 | 225 | 268 |
| six-head small ResNet, SGD, OSNMF-PGA | 178 | 77 | 247 | 246 |
| six-head small ResNet, SGD, UPGrad | 166 | 89 | 244 | 249 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 0.640 [0.623, 0.656] | 0.574 [0.543, 0.602] | 0.663 [0.643, 0.683] | 0.370 [0.351, 0.388] | 0.450 [0.427, 0.470] |
| six-head small ResNet, SGD, SVD-PGA | 0.616 [0.602, 0.629] | 0.648 [0.629, 0.668] | 0.605 [0.588, 0.621] | 0.362 [0.350, 0.374] | 0.464 [0.451, 0.478] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.634 [0.618, 0.650] | 0.695 [0.668, 0.723] | 0.613 [0.593, 0.633] | 0.383 [0.368, 0.398] | 0.494 [0.476, 0.512] |
| six-head small ResNet, SGD, UPGrad | 0.619 [0.607, 0.632] | 0.648 [0.621, 0.672] | 0.609 [0.596, 0.624] | 0.364 [0.352, 0.377] | 0.466 [0.450, 0.481] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 147 | 109 | 250 | 492 |
| six-head small ResNet, SGD, SVD-PGA | 166 | 90 | 293 | 449 |
| six-head small ResNet, SGD, OSNMF-PGA | 178 | 78 | 287 | 455 |
| six-head small ResNet, SGD, UPGrad | 166 | 90 | 290 | 452 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 0.664 [0.650, 0.678] | 0.692 [0.677, 0.708] | 0.615 [0.587, 0.640] | 0.760 [0.747, 0.773] | 0.725 [0.713, 0.736] |
| six-head small ResNet, SGD, SVD-PGA | 0.626 [0.610, 0.642] | 0.538 [0.518, 0.559] | 0.781 [0.753, 0.812] | 0.813 [0.793, 0.834] | 0.648 [0.630, 0.665] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.685 [0.671, 0.699] | 0.705 [0.689, 0.719] | 0.651 [0.623, 0.679] | 0.781 [0.767, 0.795] | 0.741 [0.729, 0.753] |
| six-head small ResNet, SGD, UPGrad | 0.654 [0.638, 0.669] | 0.617 [0.597, 0.637] | 0.720 [0.695, 0.745] | 0.796 [0.780, 0.810] | 0.695 [0.678, 0.711] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 441 | 196 | 139 | 222 |
| six-head small ResNet, SGD, SVD-PGA | 343 | 294 | 79 | 282 |
| six-head small ResNet, SGD, OSNMF-PGA | 449 | 188 | 126 | 235 |
| six-head small ResNet, SGD, UPGrad | 393 | 244 | 101 | 260 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 0.574 [0.557, 0.590] | 0.525 [0.505, 0.545] | 0.628 [0.602, 0.653] | 0.614 [0.595, 0.633] | 0.566 [0.549, 0.583] |
| six-head small ResNet, SGD, SVD-PGA | 0.520 [0.499, 0.541] | 0.270 [0.242, 0.303] | 0.801 [0.770, 0.832] | 0.605 [0.560, 0.648] | 0.373 [0.339, 0.410] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.592 [0.572, 0.611] | 0.525 [0.500, 0.551] | 0.668 [0.639, 0.699] | 0.640 [0.617, 0.664] | 0.577 [0.555, 0.598] |
| six-head small ResNet, SGD, UPGrad | 0.578 [0.559, 0.596] | 0.439 [0.412, 0.467] | 0.733 [0.710, 0.756] | 0.649 [0.625, 0.675] | 0.524 [0.499, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, MGDA-LGN | 208 | 188 | 131 | 221 |
| six-head small ResNet, SGD, SVD-PGA | 107 | 289 | 70 | 282 |
| six-head small ResNet, SGD, OSNMF-PGA | 208 | 188 | 117 | 235 |
| six-head small ResNet, SGD, UPGrad | 174 | 222 | 94 | 258 |
