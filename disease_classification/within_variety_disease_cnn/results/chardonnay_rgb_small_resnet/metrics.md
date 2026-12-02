# Disease CNN: small ResNet, Chardonnay, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.568 [0.528, 0.604] | 0.475 [0.418, 0.533] | 0.656 [0.601, 0.711] | 0.569 [0.520, 0.616] | 0.518 [0.467, 0.565] |
| small ResNet, mean pool | 0.568 [0.528, 0.604] | 0.484 [0.426, 0.541] | 0.648 [0.594, 0.696] | 0.567 [0.522, 0.612] | 0.522 [0.474, 0.565] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58 | 64 | 44 | 84 |
| small ResNet, mean pool | 59 | 63 | 45 | 83 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.656 [0.608, 0.700] | 0.523 [0.443, 0.602] | 0.728 [0.667, 0.790] | 0.511 [0.447, 0.580] | 0.517 [0.455, 0.577] |
| small ResNet, mean pool | 0.644 [0.596, 0.692] | 0.500 [0.420, 0.591] | 0.722 [0.660, 0.784] | 0.494 [0.427, 0.564] | 0.497 [0.431, 0.565] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 46 | 42 | 44 | 118 |
| small ResNet, mean pool | 44 | 44 | 45 | 117 |
