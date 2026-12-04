# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.445 [0.430, 0.461] |
| six-head CNN, SGD, MGDA | 0.829 [0.811, 0.846] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.802 | 0.369 |
| six-head CNN, SGD, LS | Cab Franc | 0.616 | 0.586 |
| six-head CNN, SGD, LS | Chardonnay | 0.252 | 0.940 |
| six-head CNN, SGD, LS | Vidal | 0.112 | 0.217 |
| six-head CNN, SGD, MGDA | Baco | 0.907 | 0.904 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.688 | 0.835 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.976 | 0.914 |
| six-head CNN, SGD, MGDA | Vidal | 0.744 | 0.674 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 199 | 3 | 0 | 46 |
| six-head CNN, SGD, LS | Cab Franc | 66 | 154 | 4 | 26 |
| six-head CNN, SGD, LS | Chardonnay | 91 | 67 | 63 | 29 |
| six-head CNN, SGD, LS | Vidal | 183 | 39 | 0 | 28 |
| six-head CNN, SGD, MGDA | Baco | 225 | 0 | 13 | 10 |
| six-head CNN, SGD, MGDA | Cab Franc | 1 | 172 | 1 | 76 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 1 | 244 | 4 |
| six-head CNN, SGD, MGDA | Vidal | 22 | 33 | 9 | 186 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.517 [0.511, 0.524] | 0.663 [0.651, 0.671] | 0.442 [0.436, 0.450] | 0.381 [0.375, 0.385] | 0.484 [0.476, 0.489] |
| six-head CNN, SGD, MGDA | 0.607 [0.592, 0.623] | 0.486 [0.459, 0.514] | 0.669 [0.651, 0.688] | 0.432 [0.413, 0.452] | 0.458 [0.437, 0.480] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 169 | 86 | 275 | 218 |
| six-head CNN, SGD, MGDA | 124 | 131 | 163 | 330 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.485 [0.476, 0.494] | 0.660 [0.648, 0.668] | 0.425 [0.414, 0.437] | 0.284 [0.278, 0.289] | 0.397 [0.390, 0.402] |
| six-head CNN, SGD, MGDA | 0.703 [0.691, 0.715] | 0.484 [0.457, 0.512] | 0.779 [0.767, 0.791] | 0.431 [0.411, 0.451] | 0.456 [0.433, 0.478] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 169 | 87 | 427 | 315 |
| six-head CNN, SGD, MGDA | 124 | 132 | 164 | 578 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.470 [0.457, 0.484] | 0.330 [0.311, 0.350] | 0.717 [0.704, 0.731] | 0.673 [0.657, 0.689] | 0.443 [0.422, 0.464] |
| six-head CNN, SGD, MGDA | 0.711 [0.698, 0.723] | 0.774 [0.757, 0.790] | 0.601 [0.579, 0.623] | 0.774 [0.764, 0.784] | 0.774 [0.763, 0.785] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 210 | 427 | 102 | 259 |
| six-head CNN, SGD, MGDA | 493 | 144 | 144 | 217 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.468 [0.455, 0.481] | 0.242 [0.222, 0.263] | 0.722 [0.707, 0.736] | 0.495 [0.469, 0.520] | 0.325 [0.303, 0.348] |
| six-head CNN, SGD, MGDA | 0.630 [0.614, 0.646] | 0.644 [0.621, 0.667] | 0.614 [0.591, 0.636] | 0.652 [0.637, 0.668] | 0.648 [0.631, 0.665] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 96 | 300 | 98 | 254 |
| six-head CNN, SGD, MGDA | 255 | 141 | 136 | 216 |
