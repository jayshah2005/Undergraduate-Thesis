# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.540 [0.512, 0.568] | 0.607 [0.574, 0.631] | 0.477 [0.430, 0.523] | 0.525 [0.500, 0.552] | 0.563 [0.538, 0.586] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 74 | 48 | 67 | 61 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.648 [0.604, 0.696] | 0.420 [0.330, 0.511] | 0.772 [0.722, 0.827] | 0.500 [0.421, 0.581] | 0.457 [0.373, 0.532] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 37 | 51 | 37 | 125 |
