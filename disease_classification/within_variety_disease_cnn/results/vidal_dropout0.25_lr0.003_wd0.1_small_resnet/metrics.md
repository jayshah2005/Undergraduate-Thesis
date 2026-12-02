# Disease CNN: small ResNet, Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.560 [0.516, 0.604] | 0.308 [0.192, 0.423] | 0.589 [0.540, 0.634] | 0.080 [0.054, 0.111] | 0.127 [0.084, 0.175] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 8 | 18 | 92 | 132 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.560 [0.512, 0.608] | 0.590 [0.532, 0.647] | 0.494 [0.416, 0.571] | 0.723 [0.687, 0.760] | 0.650 [0.602, 0.693] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 102 | 71 | 39 | 38 |
