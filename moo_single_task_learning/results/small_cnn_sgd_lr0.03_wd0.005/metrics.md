# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.851 [0.832, 0.870] |
| six-head CNN, SGD, MGDA | 0.851 [0.835, 0.867] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.948 | 0.959 |
| six-head CNN, SGD, LS | Cab Franc | 0.800 | 0.826 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.863 |
| six-head CNN, SGD, LS | Vidal | 0.676 | 0.744 |
| six-head CNN, SGD, MGDA | Baco | 0.988 | 0.928 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.764 | 0.776 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.940 | 0.971 |
| six-head CNN, SGD, MGDA | Vidal | 0.712 | 0.724 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 235 | 0 | 1 | 12 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 200 | 9 | 41 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, LS | Vidal | 10 | 42 | 29 | 169 |
| six-head CNN, SGD, MGDA | Baco | 245 | 0 | 0 | 3 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 191 | 3 | 56 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 5 | 235 | 9 |
| six-head CNN, SGD, MGDA | Vidal | 18 | 50 | 4 | 178 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.603 [0.587, 0.619] | 0.627 [0.600, 0.655] | 0.590 [0.572, 0.609] | 0.442 [0.425, 0.458] | 0.519 [0.498, 0.538] |
| six-head CNN, SGD, MGDA | 0.639 [0.626, 0.654] | 0.580 [0.549, 0.612] | 0.669 [0.655, 0.686] | 0.476 [0.459, 0.494] | 0.523 [0.502, 0.545] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 160 | 95 | 202 | 291 |
| six-head CNN, SGD, MGDA | 148 | 107 | 163 | 330 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.700 [0.688, 0.711] | 0.625 [0.598, 0.652] | 0.726 [0.714, 0.739] | 0.441 [0.425, 0.456] | 0.517 [0.498, 0.536] |
| six-head CNN, SGD, MGDA | 0.716 [0.703, 0.728] | 0.578 [0.547, 0.609] | 0.764 [0.751, 0.776] | 0.458 [0.439, 0.477] | 0.511 [0.489, 0.533] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 160 | 96 | 203 | 539 |
| six-head CNN, SGD, MGDA | 148 | 108 | 175 | 567 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.668 [0.653, 0.683] | 0.630 [0.611, 0.647] | 0.737 [0.712, 0.762] | 0.808 [0.793, 0.824] | 0.708 [0.693, 0.722] |
| six-head CNN, SGD, MGDA | 0.675 [0.658, 0.691] | 0.670 [0.648, 0.691] | 0.684 [0.662, 0.709] | 0.789 [0.776, 0.804] | 0.725 [0.708, 0.740] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 401 | 236 | 95 | 266 |
| six-head CNN, SGD, MGDA | 427 | 210 | 114 | 247 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.580 [0.561, 0.598] | 0.424 [0.396, 0.449] | 0.756 [0.730, 0.781] | 0.661 [0.634, 0.690] | 0.517 [0.491, 0.542] |
| six-head CNN, SGD, MGDA | 0.594 [0.575, 0.614] | 0.503 [0.472, 0.533] | 0.696 [0.670, 0.722] | 0.650 [0.627, 0.673] | 0.567 [0.542, 0.591] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 168 | 228 | 86 | 266 |
| six-head CNN, SGD, MGDA | 199 | 197 | 107 | 245 |
