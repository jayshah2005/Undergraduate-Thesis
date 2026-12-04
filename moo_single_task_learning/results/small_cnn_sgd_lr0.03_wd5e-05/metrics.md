# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.886 [0.872, 0.900] |
| six-head CNN, SGD, MGDA | 0.835 [0.819, 0.851] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.964 | 0.972 |
| six-head CNN, SGD, LS | Cab Franc | 0.872 | 0.801 |
| six-head CNN, SGD, LS | Chardonnay | 0.952 | 0.922 |
| six-head CNN, SGD, LS | Vidal | 0.756 | 0.851 |
| six-head CNN, SGD, MGDA | Baco | 0.911 | 0.970 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.824 | 0.715 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.944 | 0.971 |
| six-head CNN, SGD, MGDA | Vidal | 0.660 | 0.705 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 239 | 0 | 8 | 1 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 218 | 3 | 29 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 9 | 238 | 3 |
| six-head CNN, SGD, LS | Vidal | 7 | 45 | 9 | 189 |
| six-head CNN, SGD, MGDA | Baco | 226 | 0 | 0 | 22 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 206 | 2 | 42 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 9 | 236 | 5 |
| six-head CNN, SGD, MGDA | Vidal | 7 | 73 | 5 | 165 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.634 [0.618, 0.650] | 0.690 [0.663, 0.718] | 0.604 [0.584, 0.625] | 0.474 [0.458, 0.491] | 0.562 [0.543, 0.581] |
| six-head CNN, SGD, MGDA | 0.564 [0.547, 0.582] | 0.502 [0.471, 0.529] | 0.596 [0.576, 0.617] | 0.391 [0.372, 0.410] | 0.440 [0.417, 0.461] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 176 | 79 | 195 | 298 |
| six-head CNN, SGD, MGDA | 128 | 127 | 199 | 294 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.715 [0.701, 0.729] | 0.688 [0.656, 0.715] | 0.725 [0.709, 0.740] | 0.463 [0.446, 0.482] | 0.553 [0.533, 0.574] |
| six-head CNN, SGD, MGDA | 0.623 [0.607, 0.638] | 0.500 [0.469, 0.531] | 0.666 [0.648, 0.682] | 0.340 [0.322, 0.359] | 0.405 [0.382, 0.426] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 176 | 80 | 204 | 538 |
| six-head CNN, SGD, MGDA | 128 | 128 | 248 | 494 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.647 [0.634, 0.661] | 0.565 [0.548, 0.582] | 0.792 [0.770, 0.814] | 0.828 [0.813, 0.844] | 0.672 [0.657, 0.686] |
| six-head CNN, SGD, MGDA | 0.685 [0.675, 0.695] | 0.675 [0.661, 0.688] | 0.704 [0.690, 0.720] | 0.801 [0.792, 0.810] | 0.733 [0.722, 0.742] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 360 | 277 | 75 | 286 |
| six-head CNN, SGD, MGDA | 430 | 207 | 107 | 254 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.548 [0.531, 0.566] | 0.316 [0.288, 0.341] | 0.810 [0.787, 0.832] | 0.651 [0.619, 0.685] | 0.425 [0.395, 0.453] |
| six-head CNN, SGD, MGDA | 0.594 [0.580, 0.607] | 0.480 [0.460, 0.500] | 0.722 [0.705, 0.739] | 0.660 [0.644, 0.676] | 0.556 [0.537, 0.573] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 125 | 271 | 67 | 285 |
| six-head CNN, SGD, MGDA | 190 | 206 | 98 | 254 |
