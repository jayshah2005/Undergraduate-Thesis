# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.705 [0.689, 0.721] |
| six-head CNN, SGD, MGDA | 0.846 [0.829, 0.862] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.798 | 0.947 |
| six-head CNN, SGD, LS | Cab Franc | 0.656 | 0.607 |
| six-head CNN, SGD, LS | Chardonnay | 0.968 | 0.812 |
| six-head CNN, SGD, LS | Vidal | 0.400 | 0.452 |
| six-head CNN, SGD, MGDA | Baco | 0.931 | 0.959 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.720 | 0.826 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.976 | 0.891 |
| six-head CNN, SGD, MGDA | Vidal | 0.756 | 0.713 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 198 | 0 | 1 | 49 |
| six-head CNN, SGD, LS | Cab Franc | 1 | 164 | 18 | 67 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 3 | 242 | 5 |
| six-head CNN, SGD, LS | Vidal | 10 | 103 | 37 | 100 |
| six-head CNN, SGD, MGDA | Baco | 231 | 0 | 6 | 11 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 180 | 11 | 59 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, MGDA | Vidal | 10 | 38 | 13 | 189 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.519 [0.504, 0.535] | 0.682 [0.663, 0.698] | 0.434 [0.414, 0.456] | 0.384 [0.373, 0.395] | 0.492 [0.479, 0.503] |
| six-head CNN, SGD, MGDA | 0.615 [0.598, 0.631] | 0.682 [0.651, 0.714] | 0.580 [0.560, 0.600] | 0.457 [0.440, 0.472] | 0.547 [0.526, 0.567] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 81 | 279 | 214 |
| six-head CNN, SGD, MGDA | 174 | 81 | 207 | 286 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.596 [0.581, 0.610] | 0.680 [0.660, 0.695] | 0.567 [0.549, 0.585] | 0.352 [0.340, 0.363] | 0.463 [0.450, 0.476] |
| six-head CNN, SGD, MGDA | 0.691 [0.675, 0.706] | 0.680 [0.648, 0.711] | 0.695 [0.678, 0.713] | 0.435 [0.416, 0.454] | 0.530 [0.508, 0.552] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 82 | 321 | 421 |
| six-head CNN, SGD, MGDA | 174 | 82 | 226 | 516 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.570 [0.555, 0.584] | 0.553 [0.532, 0.570] | 0.601 [0.579, 0.623] | 0.710 [0.696, 0.723] | 0.621 [0.606, 0.636] |
| six-head CNN, SGD, MGDA | 0.695 [0.683, 0.707] | 0.766 [0.754, 0.779] | 0.571 [0.546, 0.593] | 0.759 [0.748, 0.769] | 0.762 [0.753, 0.772] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 352 | 285 | 144 | 217 |
| six-head CNN, SGD, MGDA | 488 | 149 | 155 | 206 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.516 [0.499, 0.532] | 0.432 [0.407, 0.457] | 0.611 [0.588, 0.634] | 0.555 [0.534, 0.574] | 0.486 [0.463, 0.507] |
| six-head CNN, SGD, MGDA | 0.611 [0.595, 0.626] | 0.634 [0.614, 0.654] | 0.585 [0.560, 0.608] | 0.632 [0.617, 0.646] | 0.633 [0.618, 0.647] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 171 | 225 | 137 | 215 |
| six-head CNN, SGD, MGDA | 251 | 145 | 146 | 206 |
