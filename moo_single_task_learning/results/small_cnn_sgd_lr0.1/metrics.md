# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.625 [0.605, 0.644] |
| six-head CNN, SGD, MGDA | 0.821 [0.802, 0.838] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.903 | 0.609 |
| six-head CNN, SGD, LS | Cab Franc | 0.644 | 0.671 |
| six-head CNN, SGD, LS | Chardonnay | 0.712 | 0.764 |
| six-head CNN, SGD, LS | Vidal | 0.244 | 0.389 |
| six-head CNN, SGD, MGDA | Baco | 0.931 | 0.975 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.684 | 0.781 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.980 | 0.857 |
| six-head CNN, SGD, MGDA | Vidal | 0.688 | 0.672 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 224 | 1 | 8 | 15 |
| six-head CNN, SGD, LS | Cab Franc | 34 | 161 | 4 | 51 |
| six-head CNN, SGD, LS | Chardonnay | 32 | 10 | 178 | 30 |
| six-head CNN, SGD, LS | Vidal | 78 | 68 | 43 | 61 |
| six-head CNN, SGD, MGDA | Baco | 231 | 0 | 6 | 11 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 171 | 10 | 69 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 1 | 245 | 4 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 47 | 25 | 172 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.552 [0.540, 0.564] | 0.545 [0.529, 0.561] | 0.556 [0.538, 0.574] | 0.388 [0.377, 0.400] | 0.454 [0.442, 0.466] |
| six-head CNN, SGD, MGDA | 0.663 [0.647, 0.680] | 0.573 [0.533, 0.612] | 0.710 [0.694, 0.726] | 0.505 [0.484, 0.527] | 0.537 [0.509, 0.564] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 139 | 116 | 219 | 274 |
| six-head CNN, SGD, MGDA | 146 | 109 | 143 | 350 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.555 [0.542, 0.568] | 0.543 [0.527, 0.559] | 0.559 [0.543, 0.575] | 0.298 [0.288, 0.308] | 0.385 [0.373, 0.397] |
| six-head CNN, SGD, MGDA | 0.737 [0.723, 0.752] | 0.570 [0.531, 0.609] | 0.795 [0.782, 0.809] | 0.490 [0.466, 0.514] | 0.527 [0.499, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 139 | 117 | 327 | 415 |
| six-head CNN, SGD, MGDA | 146 | 110 | 152 | 590 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.549 [0.535, 0.563] | 0.432 [0.413, 0.451] | 0.756 [0.731, 0.778] | 0.758 [0.738, 0.777] | 0.550 [0.533, 0.568] |
| six-head CNN, SGD, MGDA | 0.690 [0.678, 0.703] | 0.677 [0.659, 0.692] | 0.715 [0.695, 0.737] | 0.807 [0.795, 0.820] | 0.736 [0.724, 0.747] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 275 | 362 | 88 | 273 |
| six-head CNN, SGD, MGDA | 431 | 206 | 103 | 258 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.499 [0.484, 0.513] | 0.268 [0.250, 0.288] | 0.759 [0.736, 0.781] | 0.555 [0.525, 0.584] | 0.361 [0.340, 0.383] |
| six-head CNN, SGD, MGDA | 0.606 [0.590, 0.622] | 0.492 [0.470, 0.515] | 0.733 [0.710, 0.756] | 0.675 [0.655, 0.696] | 0.569 [0.549, 0.590] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 106 | 290 | 85 | 267 |
| six-head CNN, SGD, MGDA | 195 | 201 | 94 | 258 |
