# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.720 [0.703, 0.738] |
| six-head CNN, SGD, MGDA | 0.808 [0.792, 0.823] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.786 | 0.816 |
| six-head CNN, SGD, LS | Cab Franc | 0.788 | 0.743 |
| six-head CNN, SGD, LS | Chardonnay | 0.868 | 0.731 |
| six-head CNN, SGD, LS | Vidal | 0.440 | 0.558 |
| six-head CNN, SGD, MGDA | Baco | 0.810 | 1.000 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.860 | 0.721 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.924 | 0.924 |
| six-head CNN, SGD, MGDA | Vidal | 0.636 | 0.639 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 195 | 0 | 0 | 53 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 197 | 32 | 21 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 20 | 217 | 13 |
| six-head CNN, SGD, LS | Vidal | 44 | 48 | 48 | 110 |
| six-head CNN, SGD, MGDA | Baco | 201 | 0 | 0 | 47 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 215 | 0 | 35 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 11 | 231 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 0 | 72 | 19 | 159 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.559 [0.543, 0.576] | 0.580 [0.553, 0.608] | 0.548 [0.525, 0.570] | 0.399 [0.383, 0.416] | 0.473 [0.454, 0.492] |
| six-head CNN, SGD, MGDA | 0.647 [0.628, 0.666] | 0.678 [0.643, 0.710] | 0.631 [0.609, 0.655] | 0.487 [0.468, 0.507] | 0.567 [0.545, 0.589] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 148 | 107 | 223 | 270 |
| six-head CNN, SGD, MGDA | 173 | 82 | 182 | 311 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.613 [0.599, 0.626] | 0.578 [0.551, 0.605] | 0.625 [0.609, 0.640] | 0.347 [0.333, 0.362] | 0.434 [0.416, 0.452] |
| six-head CNN, SGD, MGDA | 0.690 [0.675, 0.705] | 0.676 [0.641, 0.707] | 0.695 [0.679, 0.712] | 0.434 [0.415, 0.452] | 0.528 [0.506, 0.549] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 148 | 108 | 278 | 464 |
| six-head CNN, SGD, MGDA | 173 | 83 | 226 | 516 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.560 [0.546, 0.574] | 0.465 [0.446, 0.484] | 0.729 [0.715, 0.742] | 0.751 [0.739, 0.764] | 0.574 [0.557, 0.592] |
| six-head CNN, SGD, MGDA | 0.687 [0.675, 0.699] | 0.699 [0.686, 0.711] | 0.668 [0.643, 0.693] | 0.788 [0.775, 0.800] | 0.740 [0.730, 0.751] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 296 | 341 | 98 | 263 |
| six-head CNN, SGD, MGDA | 445 | 192 | 120 | 241 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.500 [0.488, 0.512] | 0.283 [0.265, 0.301] | 0.744 [0.730, 0.761] | 0.554 [0.533, 0.576] | 0.375 [0.355, 0.394] |
| six-head CNN, SGD, MGDA | 0.595 [0.579, 0.611] | 0.515 [0.495, 0.535] | 0.685 [0.659, 0.707] | 0.648 [0.627, 0.667] | 0.574 [0.556, 0.592] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 112 | 284 | 90 | 262 |
| six-head CNN, SGD, MGDA | 204 | 192 | 111 | 241 |
