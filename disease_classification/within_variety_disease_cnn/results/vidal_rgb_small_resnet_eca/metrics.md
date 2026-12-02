# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.568 [0.524, 0.608] | 0.231 [0.192, 0.308] | 0.607 [0.558, 0.652] | 0.064 [0.050, 0.085] | 0.100 [0.079, 0.133] |
| small ResNet + ECA, mean pool | 0.536 [0.500, 0.572] | 0.308 [0.192, 0.423] | 0.562 [0.527, 0.598] | 0.075 [0.049, 0.103] | 0.121 [0.078, 0.167] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 6 | 20 | 88 | 136 |
| small ResNet + ECA, mean pool | 8 | 18 | 98 | 126 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.468 [0.424, 0.512] | 0.410 [0.358, 0.462] | 0.597 [0.506, 0.688] | 0.696 [0.643, 0.750] | 0.516 [0.468, 0.564] |
| small ResNet + ECA, mean pool | 0.496 [0.452, 0.544] | 0.457 [0.405, 0.503] | 0.584 [0.494, 0.675] | 0.712 [0.664, 0.763] | 0.556 [0.509, 0.602] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 71 | 102 | 31 | 46 |
| small ResNet + ECA, mean pool | 79 | 94 | 32 | 45 |
