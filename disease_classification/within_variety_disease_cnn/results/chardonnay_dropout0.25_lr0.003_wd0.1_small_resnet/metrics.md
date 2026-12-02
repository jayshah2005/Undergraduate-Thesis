# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.544 [0.512, 0.576] | 0.574 [0.533, 0.615] | 0.516 [0.469, 0.562] | 0.530 [0.500, 0.564] | 0.551 [0.516, 0.583] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 70 | 52 | 62 | 66 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.608 [0.560, 0.660] | 0.443 [0.352, 0.534] | 0.698 [0.636, 0.759] | 0.443 [0.376, 0.519] | 0.443 [0.370, 0.515] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 39 | 49 | 49 | 113 |
