# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.702 [0.685, 0.718] |
| six-head CNN, SGD, MGDA | 0.783 [0.766, 0.801] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.988 | 0.875 |
| six-head CNN, SGD, LS | Cab Franc | 0.464 | 0.674 |
| six-head CNN, SGD, LS | Chardonnay | 0.748 | 0.817 |
| six-head CNN, SGD, LS | Vidal | 0.612 | 0.483 |
| six-head CNN, SGD, MGDA | Baco | 0.823 | 0.962 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.736 | 0.692 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.964 | 0.923 |
| six-head CNN, SGD, MGDA | Vidal | 0.608 | 0.587 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 245 | 0 | 0 | 3 |
| six-head CNN, SGD, LS | Cab Franc | 3 | 116 | 21 | 110 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 12 | 187 | 51 |
| six-head CNN, SGD, LS | Vidal | 32 | 44 | 21 | 153 |
| six-head CNN, SGD, MGDA | Baco | 204 | 1 | 0 | 43 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 184 | 11 | 55 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, MGDA | Vidal | 8 | 81 | 9 | 152 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.529 [0.515, 0.544] | 0.682 [0.663, 0.702] | 0.450 [0.430, 0.471] | 0.391 [0.380, 0.402] | 0.497 [0.485, 0.510] |
| six-head CNN, SGD, MGDA | 0.608 [0.590, 0.626] | 0.584 [0.549, 0.616] | 0.621 [0.600, 0.641] | 0.443 [0.422, 0.462] | 0.504 [0.480, 0.527] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 81 | 271 | 222 |
| six-head CNN, SGD, MGDA | 149 | 106 | 187 | 306 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.535 [0.523, 0.547] | 0.680 [0.660, 0.699] | 0.485 [0.470, 0.500] | 0.313 [0.304, 0.322] | 0.429 [0.417, 0.439] |
| six-head CNN, SGD, MGDA | 0.704 [0.691, 0.717] | 0.582 [0.547, 0.613] | 0.747 [0.733, 0.760] | 0.442 [0.423, 0.462] | 0.503 [0.479, 0.525] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 82 | 382 | 360 |
| six-head CNN, SGD, MGDA | 149 | 107 | 188 | 554 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.461 [0.448, 0.474] | 0.284 [0.265, 0.303] | 0.773 [0.756, 0.789] | 0.688 [0.665, 0.711] | 0.402 [0.381, 0.423] |
| six-head CNN, SGD, MGDA | 0.642 [0.628, 0.656] | 0.590 [0.573, 0.606] | 0.734 [0.709, 0.759] | 0.797 [0.781, 0.813] | 0.678 [0.664, 0.692] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 181 | 456 | 82 | 279 |
| six-head CNN, SGD, MGDA | 376 | 261 | 96 | 265 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.457 [0.445, 0.471] | 0.169 [0.152, 0.187] | 0.781 [0.761, 0.798] | 0.465 [0.432, 0.500] | 0.248 [0.224, 0.272] |
| six-head CNN, SGD, MGDA | 0.549 [0.533, 0.567] | 0.371 [0.351, 0.394] | 0.750 [0.722, 0.776] | 0.626 [0.598, 0.655] | 0.466 [0.444, 0.489] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 67 | 329 | 77 | 275 |
| six-head CNN, SGD, MGDA | 147 | 249 | 88 | 264 |
