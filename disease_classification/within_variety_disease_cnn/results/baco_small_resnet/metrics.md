# Disease CNN: small ResNet, Baco, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.585 [0.556, 0.613] | 0.589 [0.533, 0.636] | 0.582 [0.546, 0.610] | 0.516 [0.487, 0.544] | 0.550 [0.511, 0.584] |
| small ResNet, mean pool | 0.560 [0.536, 0.585] | 0.477 [0.439, 0.514] | 0.624 [0.596, 0.652] | 0.490 [0.462, 0.519] | 0.483 [0.452, 0.516] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 63 | 44 | 59 | 82 |
| small ResNet, mean pool | 51 | 56 | 53 | 88 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.488 [0.440, 0.536] | 0.407 [0.348, 0.467] | 0.584 [0.504, 0.655] | 0.539 [0.481, 0.596] | 0.464 [0.409, 0.520] |
| small ResNet, mean pool | 0.500 [0.464, 0.536] | 0.422 [0.370, 0.474] | 0.593 [0.540, 0.646] | 0.553 [0.510, 0.598] | 0.479 [0.431, 0.525] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55 | 80 | 47 | 66 |
| small ResNet, mean pool | 57 | 78 | 46 | 67 |
