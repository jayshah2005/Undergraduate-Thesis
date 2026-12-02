# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 [0.532, 0.588] | 0.598 [0.566, 0.631] | 0.523 [0.477, 0.570] | 0.545 [0.518, 0.573] | 0.570 [0.544, 0.595] |
| small ResNet, mean pool | 0.564 [0.536, 0.592] | 0.574 [0.541, 0.607] | 0.555 [0.508, 0.602] | 0.551 [0.523, 0.582] | 0.562 [0.532, 0.590] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73 | 49 | 61 | 67 |
| small ResNet, mean pool | 70 | 52 | 57 | 71 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.568 [0.528, 0.608] | 0.455 [0.364, 0.534] | 0.630 [0.586, 0.673] | 0.400 [0.346, 0.452] | 0.426 [0.359, 0.487] |
| small ResNet, mean pool | 0.612 [0.560, 0.664] | 0.511 [0.420, 0.591] | 0.667 [0.599, 0.728] | 0.455 [0.394, 0.520] | 0.481 [0.415, 0.545] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 40 | 48 | 60 | 102 |
| small ResNet, mean pool | 45 | 43 | 54 | 108 |
