# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.842 [0.824, 0.859] |
| six-head CNN, SGD, MGDA | 0.835 [0.819, 0.851] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.863 | 0.907 |
| six-head CNN, SGD, LS | Cab Franc | 0.836 | 0.886 |
| six-head CNN, SGD, LS | Chardonnay | 0.968 | 0.829 |
| six-head CNN, SGD, LS | Vidal | 0.700 | 0.748 |
| six-head CNN, SGD, MGDA | Baco | 1.000 | 0.908 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.620 | 0.856 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.936 | 0.963 |
| six-head CNN, SGD, MGDA | Vidal | 0.784 | 0.651 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 214 | 0 | 11 | 23 |
| six-head CNN, SGD, LS | Cab Franc | 1 | 209 | 11 | 29 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, SGD, LS | Vidal | 21 | 26 | 28 | 175 |
| six-head CNN, SGD, MGDA | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 155 | 5 | 90 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 1 | 234 | 15 |
| six-head CNN, SGD, MGDA | Vidal | 25 | 25 | 4 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.604 [0.587, 0.622] | 0.647 [0.612, 0.682] | 0.582 [0.562, 0.602] | 0.445 [0.427, 0.462] | 0.527 [0.505, 0.549] |
| six-head CNN, SGD, MGDA | 0.614 [0.596, 0.631] | 0.561 [0.529, 0.592] | 0.641 [0.621, 0.661] | 0.447 [0.426, 0.467] | 0.497 [0.473, 0.521] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 90 | 206 | 287 |
| six-head CNN, SGD, MGDA | 143 | 112 | 177 | 316 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.679 [0.663, 0.694] | 0.645 [0.609, 0.680] | 0.691 [0.674, 0.708] | 0.419 [0.400, 0.437] | 0.508 [0.484, 0.529] |
| six-head CNN, SGD, MGDA | 0.675 [0.658, 0.692] | 0.559 [0.523, 0.590] | 0.716 [0.695, 0.733] | 0.404 [0.383, 0.426] | 0.469 [0.445, 0.493] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 91 | 229 | 513 |
| six-head CNN, SGD, MGDA | 143 | 113 | 211 | 531 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.685 [0.670, 0.700] | 0.716 [0.697, 0.735] | 0.632 [0.609, 0.654] | 0.774 [0.763, 0.786] | 0.744 [0.731, 0.758] |
| six-head CNN, SGD, MGDA | 0.662 [0.647, 0.678] | 0.659 [0.641, 0.680] | 0.668 [0.643, 0.695] | 0.778 [0.764, 0.792] | 0.714 [0.699, 0.729] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 456 | 181 | 133 | 228 |
| six-head CNN, SGD, MGDA | 420 | 217 | 120 | 241 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.595 [0.576, 0.614] | 0.553 [0.523, 0.581] | 0.642 [0.619, 0.665] | 0.635 [0.615, 0.654] | 0.591 [0.568, 0.612] |
| six-head CNN, SGD, MGDA | 0.567 [0.547, 0.588] | 0.465 [0.434, 0.495] | 0.682 [0.656, 0.707] | 0.622 [0.597, 0.647] | 0.532 [0.506, 0.557] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 219 | 177 | 126 | 226 |
| six-head CNN, SGD, MGDA | 184 | 212 | 112 | 240 |
