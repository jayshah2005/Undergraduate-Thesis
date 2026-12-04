# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.884 [0.869, 0.898] |
| six-head CNN, SGD, MGDA | 0.887 [0.873, 0.901] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.935 | 0.979 |
| six-head CNN, SGD, LS | Cab Franc | 0.828 | 0.818 |
| six-head CNN, SGD, LS | Chardonnay | 0.976 | 0.968 |
| six-head CNN, SGD, LS | Vidal | 0.796 | 0.777 |
| six-head CNN, SGD, MGDA | Baco | 0.976 | 0.996 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.872 | 0.765 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.912 | 0.974 |
| six-head CNN, SGD, MGDA | Vidal | 0.788 | 0.835 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 232 | 0 | 4 | 12 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 207 | 4 | 39 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, LS | Vidal | 5 | 46 | 0 | 199 |
| six-head CNN, SGD, MGDA | Baco | 242 | 0 | 6 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 218 | 0 | 32 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 15 | 228 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 52 | 0 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.588 [0.575, 0.600] | 0.725 [0.706, 0.745] | 0.517 [0.501, 0.533] | 0.437 [0.426, 0.448] | 0.546 [0.532, 0.558] |
| six-head CNN, SGD, MGDA | 0.557 [0.540, 0.576] | 0.639 [0.604, 0.675] | 0.515 [0.493, 0.538] | 0.405 [0.388, 0.423] | 0.496 [0.474, 0.518] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 70 | 238 | 255 |
| six-head CNN, SGD, MGDA | 163 | 92 | 239 | 254 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.675 [0.662, 0.687] | 0.723 [0.703, 0.742] | 0.659 [0.644, 0.674] | 0.422 [0.410, 0.435] | 0.533 [0.519, 0.547] |
| six-head CNN, SGD, MGDA | 0.634 [0.618, 0.648] | 0.637 [0.598, 0.672] | 0.633 [0.617, 0.650] | 0.375 [0.357, 0.391] | 0.472 [0.449, 0.494] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 71 | 253 | 489 |
| six-head CNN, SGD, MGDA | 163 | 93 | 272 | 470 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.690 [0.676, 0.703] | 0.661 [0.645, 0.677] | 0.742 [0.720, 0.765] | 0.819 [0.806, 0.832] | 0.732 [0.719, 0.744] |
| six-head CNN, SGD, MGDA | 0.690 [0.681, 0.698] | 0.667 [0.656, 0.677] | 0.731 [0.715, 0.748] | 0.814 [0.804, 0.823] | 0.733 [0.725, 0.741] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 421 | 216 | 93 | 268 |
| six-head CNN, SGD, MGDA | 425 | 212 | 97 | 264 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.603 [0.587, 0.619] | 0.465 [0.442, 0.487] | 0.759 [0.736, 0.781] | 0.684 [0.661, 0.707] | 0.553 [0.533, 0.574] |
| six-head CNN, SGD, MGDA | 0.599 [0.587, 0.611] | 0.465 [0.447, 0.480] | 0.750 [0.733, 0.767] | 0.676 [0.660, 0.694] | 0.551 [0.536, 0.565] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 184 | 212 | 85 | 267 |
| six-head CNN, SGD, MGDA | 184 | 212 | 88 | 264 |
