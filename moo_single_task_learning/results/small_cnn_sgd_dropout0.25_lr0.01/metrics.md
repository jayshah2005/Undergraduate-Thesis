# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.894 [0.880, 0.907] |
| six-head CNN, SGD, MGDA | 0.831 [0.815, 0.847] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.964 | 0.992 |
| six-head CNN, SGD, LS | Cab Franc | 0.804 | 0.845 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.968 |
| six-head CNN, SGD, LS | Vidal | 0.828 | 0.778 |
| six-head CNN, SGD, MGDA | Baco | 0.867 | 0.995 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.864 | 0.671 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.868 | 0.931 |
| six-head CNN, SGD, MGDA | Vidal | 0.724 | 0.797 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 239 | 0 | 0 | 9 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 201 | 3 | 46 |
| six-head CNN, SGD, LS | Chardonnay | 1 | 0 | 245 | 4 |
| six-head CNN, SGD, LS | Vidal | 1 | 37 | 5 | 207 |
| six-head CNN, SGD, MGDA | Baco | 215 | 15 | 10 | 8 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 216 | 0 | 34 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 29 | 217 | 4 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 62 | 6 | 181 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.618 [0.607, 0.627] | 0.800 [0.780, 0.816] | 0.523 [0.511, 0.535] | 0.465 [0.456, 0.473] | 0.588 [0.576, 0.598] |
| six-head CNN, SGD, MGDA | 0.559 [0.539, 0.579] | 0.506 [0.467, 0.545] | 0.586 [0.566, 0.609] | 0.387 [0.365, 0.410] | 0.439 [0.411, 0.467] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 204 | 51 | 235 | 258 |
| six-head CNN, SGD, MGDA | 129 | 126 | 204 | 289 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.704 [0.695, 0.713] | 0.797 [0.777, 0.812] | 0.673 [0.662, 0.683] | 0.456 [0.446, 0.466] | 0.580 [0.568, 0.591] |
| six-head CNN, SGD, MGDA | 0.614 [0.597, 0.630] | 0.504 [0.465, 0.543] | 0.652 [0.633, 0.671] | 0.333 [0.312, 0.354] | 0.401 [0.375, 0.427] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 204 | 52 | 243 | 499 |
| six-head CNN, SGD, MGDA | 129 | 127 | 258 | 484 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.684 [0.674, 0.693] | 0.625 [0.612, 0.636] | 0.789 [0.773, 0.809] | 0.840 [0.828, 0.852] | 0.716 [0.706, 0.726] |
| six-head CNN, SGD, MGDA | 0.684 [0.670, 0.698] | 0.732 [0.716, 0.747] | 0.601 [0.576, 0.629] | 0.764 [0.752, 0.777] | 0.747 [0.735, 0.759] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 398 | 239 | 76 | 285 |
| six-head CNN, SGD, MGDA | 466 | 171 | 144 | 217 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.594 [0.580, 0.606] | 0.402 [0.384, 0.419] | 0.810 [0.793, 0.827] | 0.704 [0.683, 0.726] | 0.511 [0.493, 0.529] |
| six-head CNN, SGD, MGDA | 0.596 [0.579, 0.614] | 0.581 [0.558, 0.604] | 0.614 [0.588, 0.642] | 0.628 [0.610, 0.647] | 0.604 [0.585, 0.621] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 159 | 237 | 67 | 285 |
| six-head CNN, SGD, MGDA | 230 | 166 | 136 | 216 |
