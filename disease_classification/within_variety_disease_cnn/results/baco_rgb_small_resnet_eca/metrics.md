# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.540 [0.500, 0.577] | 0.551 [0.505, 0.607] | 0.532 [0.482, 0.582] | 0.472 [0.434, 0.508] | 0.509 [0.470, 0.547] |
| small ResNet + ECA, mean pool | 0.532 [0.492, 0.577] | 0.421 [0.346, 0.495] | 0.617 [0.574, 0.660] | 0.455 [0.398, 0.509] | 0.437 [0.374, 0.498] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 59 | 48 | 66 | 75 |
| small ResNet + ECA, mean pool | 45 | 62 | 54 | 87 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.532 [0.484, 0.581] | 0.600 [0.533, 0.667] | 0.451 [0.381, 0.522] | 0.566 [0.523, 0.610] | 0.583 [0.535, 0.631] |
| small ResNet + ECA, mean pool | 0.516 [0.468, 0.565] | 0.385 [0.319, 0.452] | 0.673 [0.602, 0.743] | 0.584 [0.517, 0.656] | 0.464 [0.402, 0.528] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 81 | 54 | 62 | 51 |
| small ResNet + ECA, mean pool | 52 | 83 | 37 | 76 |
