# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.557 [0.539, 0.578] | 0.714 [0.682, 0.745] | 0.477 [0.452, 0.501] | 0.414 [0.399, 0.430] | 0.524 [0.505, 0.544] |
| CNN, mean pool | 0.586 [0.567, 0.604] | 0.635 [0.604, 0.663] | 0.560 [0.535, 0.584] | 0.427 [0.410, 0.445] | 0.511 [0.490, 0.531] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 182 | 73 | 258 | 235 |
| CNN, mean pool | 162 | 93 | 217 | 276 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.653 [0.636, 0.669] | 0.590 [0.567, 0.611] | 0.765 [0.737, 0.789] | 0.816 [0.798, 0.833] | 0.685 [0.667, 0.701] |
| CNN, mean pool | 0.678 [0.660, 0.694] | 0.641 [0.619, 0.661] | 0.745 [0.717, 0.776] | 0.816 [0.798, 0.834] | 0.718 [0.700, 0.733] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 376 | 261 | 85 | 276 |
| CNN, mean pool | 408 | 229 | 92 | 269 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.575 [0.555, 0.595] | 0.391 [0.361, 0.422] | 0.781 [0.756, 0.807] | 0.668 [0.637, 0.700] | 0.494 [0.463, 0.523] |
| CNN, mean pool | 0.598 [0.576, 0.620] | 0.452 [0.422, 0.485] | 0.761 [0.733, 0.793] | 0.681 [0.649, 0.711] | 0.543 [0.513, 0.573] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 155 | 241 | 77 | 275 |
| CNN, mean pool | 179 | 217 | 84 | 268 |
