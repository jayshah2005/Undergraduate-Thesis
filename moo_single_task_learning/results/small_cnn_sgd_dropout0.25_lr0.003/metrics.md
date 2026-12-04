# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.904 [0.891, 0.917] |
| six-head CNN, SGD, MGDA | 0.879 [0.863, 0.895] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.956 | 0.975 |
| six-head CNN, SGD, LS | Cab Franc | 0.824 | 0.900 |
| six-head CNN, SGD, LS | Chardonnay | 0.988 | 0.957 |
| six-head CNN, SGD, LS | Vidal | 0.848 | 0.791 |
| six-head CNN, SGD, MGDA | Baco | 0.968 | 0.976 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.808 | 0.798 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.968 | 0.972 |
| six-head CNN, SGD, MGDA | Vidal | 0.772 | 0.772 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237 | 0 | 0 | 11 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 206 | 1 | 43 |
| six-head CNN, SGD, LS | Chardonnay | 1 | 0 | 247 | 2 |
| six-head CNN, SGD, LS | Vidal | 5 | 23 | 10 | 212 |
| six-head CNN, SGD, MGDA | Baco | 240 | 0 | 1 | 7 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 202 | 6 | 42 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 51 | 0 | 193 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.576 [0.563, 0.590] | 0.745 [0.722, 0.765] | 0.489 [0.473, 0.505] | 0.430 [0.419, 0.440] | 0.545 [0.532, 0.557] |
| six-head CNN, SGD, MGDA | 0.592 [0.578, 0.607] | 0.522 [0.498, 0.545] | 0.629 [0.611, 0.647] | 0.421 [0.405, 0.437] | 0.466 [0.449, 0.484] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 190 | 65 | 252 | 241 |
| six-head CNN, SGD, MGDA | 133 | 122 | 183 | 310 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.642 [0.629, 0.655] | 0.742 [0.719, 0.762] | 0.608 [0.590, 0.624] | 0.395 [0.383, 0.407] | 0.516 [0.502, 0.529] |
| six-head CNN, SGD, MGDA | 0.671 [0.657, 0.684] | 0.520 [0.496, 0.543] | 0.724 [0.706, 0.740] | 0.393 [0.376, 0.412] | 0.448 [0.430, 0.466] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 190 | 66 | 291 | 451 |
| six-head CNN, SGD, MGDA | 133 | 123 | 205 | 537 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.689 [0.676, 0.701] | 0.636 [0.620, 0.651] | 0.784 [0.765, 0.803] | 0.839 [0.826, 0.852] | 0.723 [0.710, 0.735] |
| six-head CNN, SGD, MGDA | 0.687 [0.675, 0.699] | 0.662 [0.648, 0.675] | 0.731 [0.712, 0.753] | 0.813 [0.801, 0.827] | 0.730 [0.719, 0.741] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 405 | 232 | 78 | 283 |
| six-head CNN, SGD, MGDA | 422 | 215 | 97 | 264 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.602 [0.586, 0.618] | 0.422 [0.399, 0.444] | 0.804 [0.784, 0.824] | 0.708 [0.684, 0.731] | 0.528 [0.506, 0.550] |
| six-head CNN, SGD, MGDA | 0.598 [0.582, 0.614] | 0.465 [0.444, 0.487] | 0.747 [0.724, 0.770] | 0.674 [0.652, 0.696] | 0.550 [0.531, 0.569] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 167 | 229 | 69 | 283 |
| six-head CNN, SGD, MGDA | 184 | 212 | 89 | 263 |
