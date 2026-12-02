# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.577 [0.556, 0.597] | 0.477 [0.449, 0.505] | 0.652 [0.624, 0.681] | 0.510 [0.485, 0.536] | 0.493 [0.468, 0.517] |
| small ResNet + ECA, mean pool | 0.556 [0.516, 0.597] | 0.579 [0.514, 0.645] | 0.539 [0.489, 0.596] | 0.488 [0.448, 0.528] | 0.530 [0.483, 0.575] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 51 | 56 | 49 | 92 |
| small ResNet + ECA, mean pool | 62 | 45 | 65 | 76 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.488 [0.440, 0.536] | 0.474 [0.407, 0.541] | 0.504 [0.434, 0.575] | 0.533 [0.483, 0.584] | 0.502 [0.448, 0.554] |
| small ResNet + ECA, mean pool | 0.500 [0.448, 0.548] | 0.407 [0.341, 0.481] | 0.611 [0.531, 0.681] | 0.556 [0.491, 0.619] | 0.470 [0.405, 0.533] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 64 | 71 | 56 | 57 |
| small ResNet + ECA, mean pool | 55 | 80 | 44 | 69 |
