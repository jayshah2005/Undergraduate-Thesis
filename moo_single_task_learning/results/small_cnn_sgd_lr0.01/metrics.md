# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.893 [0.880, 0.906] |
| six-head CNN, SGD, MGDA | 0.846 [0.828, 0.862] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.940 | 0.903 |
| six-head CNN, SGD, LS | Cab Franc | 0.852 | 0.899 |
| six-head CNN, SGD, LS | Chardonnay | 0.972 | 0.957 |
| six-head CNN, SGD, LS | Vidal | 0.808 | 0.811 |
| six-head CNN, SGD, MGDA | Baco | 0.956 | 0.922 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.756 | 0.778 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.944 | 0.897 |
| six-head CNN, SGD, MGDA | Vidal | 0.728 | 0.774 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 233 | 0 | 6 | 9 |
| six-head CNN, SGD, LS | Cab Franc | 4 | 213 | 1 | 32 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 243 | 6 |
| six-head CNN, SGD, LS | Vidal | 21 | 23 | 4 | 202 |
| six-head CNN, SGD, MGDA | Baco | 237 | 0 | 10 | 1 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 189 | 11 | 50 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 12 | 236 | 2 |
| six-head CNN, SGD, MGDA | Vidal | 20 | 42 | 6 | 182 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.632 [0.622, 0.643] | 0.639 [0.624, 0.655] | 0.629 [0.617, 0.643] | 0.471 [0.460, 0.482] | 0.542 [0.531, 0.553] |
| six-head CNN, SGD, MGDA | 0.545 [0.533, 0.557] | 0.761 [0.737, 0.780] | 0.434 [0.422, 0.448] | 0.410 [0.401, 0.419] | 0.533 [0.520, 0.544] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 163 | 92 | 183 | 310 |
| six-head CNN, SGD, MGDA | 194 | 61 | 279 | 214 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.721 [0.713, 0.729] | 0.637 [0.621, 0.652] | 0.751 [0.741, 0.760] | 0.468 [0.457, 0.480] | 0.540 [0.528, 0.551] |
| six-head CNN, SGD, MGDA | 0.608 [0.600, 0.617] | 0.758 [0.734, 0.777] | 0.557 [0.549, 0.566] | 0.371 [0.363, 0.379] | 0.498 [0.486, 0.509] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 163 | 93 | 185 | 557 |
| six-head CNN, SGD, MGDA | 194 | 62 | 329 | 413 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.664 [0.652, 0.677] | 0.611 [0.595, 0.628] | 0.759 [0.740, 0.778] | 0.817 [0.805, 0.830] | 0.699 [0.686, 0.712] |
| six-head CNN, SGD, MGDA | 0.662 [0.650, 0.674] | 0.631 [0.615, 0.645] | 0.717 [0.698, 0.737] | 0.798 [0.786, 0.810] | 0.705 [0.693, 0.717] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 389 | 248 | 87 | 274 |
| six-head CNN, SGD, MGDA | 402 | 235 | 102 | 259 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.568 [0.552, 0.584] | 0.381 [0.356, 0.407] | 0.778 [0.759, 0.798] | 0.659 [0.634, 0.684] | 0.483 [0.457, 0.507] |
| six-head CNN, SGD, MGDA | 0.566 [0.549, 0.582] | 0.417 [0.391, 0.439] | 0.733 [0.713, 0.753] | 0.637 [0.615, 0.659] | 0.504 [0.481, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 151 | 245 | 78 | 274 |
| six-head CNN, SGD, MGDA | 165 | 231 | 94 | 258 |
