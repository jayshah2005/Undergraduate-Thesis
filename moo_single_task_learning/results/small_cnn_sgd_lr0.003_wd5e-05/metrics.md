# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.892 [0.878, 0.905] |
| six-head CNN, SGD, MGDA | 0.860 [0.846, 0.874] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.903 | 0.982 |
| six-head CNN, SGD, LS | Cab Franc | 0.888 | 0.816 |
| six-head CNN, SGD, LS | Chardonnay | 0.972 | 0.957 |
| six-head CNN, SGD, LS | Vidal | 0.804 | 0.824 |
| six-head CNN, SGD, MGDA | Baco | 0.988 | 1.000 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.884 | 0.720 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.904 | 0.946 |
| six-head CNN, SGD, MGDA | Vidal | 0.664 | 0.802 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 224 | 5 | 6 | 13 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 222 | 1 | 27 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 4 | 243 | 3 |
| six-head CNN, SGD, LS | Vidal | 4 | 41 | 4 | 201 |
| six-head CNN, SGD, MGDA | Baco | 245 | 0 | 1 | 2 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 221 | 0 | 29 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 14 | 226 | 10 |
| six-head CNN, SGD, MGDA | Vidal | 0 | 72 | 12 | 166 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.590 [0.578, 0.602] | 0.737 [0.718, 0.757] | 0.513 [0.499, 0.529] | 0.439 [0.429, 0.449] | 0.551 [0.537, 0.562] |
| six-head CNN, SGD, MGDA | 0.606 [0.584, 0.627] | 0.690 [0.647, 0.729] | 0.562 [0.538, 0.586] | 0.449 [0.428, 0.469] | 0.544 [0.518, 0.569] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 188 | 67 | 240 | 253 |
| six-head CNN, SGD, MGDA | 176 | 79 | 216 | 277 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.682 [0.671, 0.692] | 0.734 [0.711, 0.754] | 0.664 [0.651, 0.677] | 0.430 [0.418, 0.442] | 0.543 [0.529, 0.555] |
| six-head CNN, SGD, MGDA | 0.695 [0.678, 0.713] | 0.688 [0.648, 0.730] | 0.698 [0.681, 0.716] | 0.440 [0.419, 0.462] | 0.537 [0.511, 0.562] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 188 | 68 | 249 | 493 |
| six-head CNN, SGD, MGDA | 176 | 80 | 224 | 518 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.697 [0.683, 0.709] | 0.678 [0.661, 0.694] | 0.731 [0.709, 0.753] | 0.817 [0.803, 0.829] | 0.741 [0.728, 0.753] |
| six-head CNN, SGD, MGDA | 0.684 [0.673, 0.695] | 0.659 [0.645, 0.672] | 0.729 [0.709, 0.748] | 0.811 [0.800, 0.822] | 0.727 [0.717, 0.737] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 432 | 205 | 97 | 264 |
| six-head CNN, SGD, MGDA | 420 | 217 | 98 | 263 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.611 [0.594, 0.627] | 0.490 [0.465, 0.513] | 0.747 [0.724, 0.770] | 0.686 [0.663, 0.709] | 0.571 [0.550, 0.592] |
| six-head CNN, SGD, MGDA | 0.591 [0.575, 0.606] | 0.452 [0.429, 0.475] | 0.747 [0.724, 0.767] | 0.668 [0.646, 0.688] | 0.539 [0.519, 0.559] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 194 | 202 | 89 | 263 |
| six-head CNN, SGD, MGDA | 179 | 217 | 89 | 263 |
