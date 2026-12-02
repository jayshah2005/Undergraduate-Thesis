# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.587 [0.567, 0.606] | 0.655 [0.624, 0.686] | 0.552 [0.525, 0.576] | 0.430 [0.412, 0.448] | 0.519 [0.498, 0.540] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 167 | 88 | 221 | 272 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.663 [0.645, 0.680] | 0.626 [0.604, 0.648] | 0.729 [0.698, 0.759] | 0.803 [0.785, 0.821] | 0.704 [0.686, 0.721] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 399 | 238 | 98 | 263 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.574 [0.552, 0.595] | 0.422 [0.389, 0.455] | 0.744 [0.713, 0.776] | 0.650 [0.618, 0.682] | 0.511 [0.481, 0.542] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 167 | 229 | 90 | 262 |
