# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.574 [0.552, 0.594] | 0.745 [0.702, 0.784] | 0.485 [0.460, 0.509] | 0.428 [0.410, 0.445] | 0.544 [0.519, 0.566] |
| CNN + ECA, mean pool | 0.576 [0.555, 0.598] | 0.706 [0.659, 0.749] | 0.509 [0.487, 0.533] | 0.427 [0.406, 0.445] | 0.532 [0.504, 0.557] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 190 | 65 | 254 | 239 |
| CNN + ECA, mean pool | 180 | 75 | 242 | 251 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 [0.636, 0.675] | 0.609 [0.582, 0.634] | 0.740 [0.712, 0.770] | 0.805 [0.785, 0.825] | 0.693 [0.672, 0.713] |
| CNN + ECA, mean pool | 0.652 [0.632, 0.671] | 0.601 [0.576, 0.626] | 0.742 [0.712, 0.773] | 0.805 [0.785, 0.823] | 0.688 [0.668, 0.708] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 388 | 249 | 94 | 267 |
| CNN + ECA, mean pool | 383 | 254 | 93 | 268 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.583 [0.559, 0.607] | 0.432 [0.394, 0.467] | 0.753 [0.722, 0.781] | 0.663 [0.629, 0.697] | 0.523 [0.489, 0.555] |
| CNN + ECA, mean pool | 0.580 [0.557, 0.603] | 0.424 [0.389, 0.457] | 0.756 [0.724, 0.787] | 0.661 [0.629, 0.694] | 0.517 [0.484, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 171 | 225 | 87 | 265 |
| CNN + ECA, mean pool | 168 | 228 | 86 | 266 |
