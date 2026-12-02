# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.544 [0.516, 0.576] | 0.574 [0.541, 0.607] | 0.516 [0.469, 0.562] | 0.530 [0.504, 0.560] | 0.551 [0.524, 0.579] |
| small ResNet + ECA, mean pool | 0.572 [0.540, 0.600] | 0.607 [0.574, 0.639] | 0.539 [0.484, 0.594] | 0.556 [0.526, 0.587] | 0.580 [0.553, 0.604] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70 | 52 | 62 | 66 |
| small ResNet + ECA, mean pool | 74 | 48 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.640 [0.592, 0.684] | 0.443 [0.352, 0.534] | 0.747 [0.691, 0.802] | 0.487 [0.413, 0.558] | 0.464 [0.384, 0.535] |
| small ResNet + ECA, mean pool | 0.616 [0.572, 0.660] | 0.500 [0.420, 0.580] | 0.679 [0.630, 0.729] | 0.458 [0.402, 0.516] | 0.478 [0.413, 0.538] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 39 | 49 | 41 | 121 |
| small ResNet + ECA, mean pool | 44 | 44 | 52 | 110 |
