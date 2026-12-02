# Disease CNN: small ResNet, Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.468 [0.420, 0.516] | 0.500 [0.385, 0.615] | 0.464 [0.411, 0.518] | 0.098 [0.073, 0.122] | 0.164 [0.123, 0.205] |
| small ResNet, mean pool | 0.424 [0.376, 0.476] | 0.577 [0.462, 0.731] | 0.406 [0.357, 0.464] | 0.101 [0.078, 0.126] | 0.172 [0.133, 0.214] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 13 | 13 | 120 | 104 |
| small ResNet, mean pool | 15 | 11 | 133 | 91 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.476 [0.428, 0.524] | 0.445 [0.387, 0.503] | 0.545 [0.468, 0.623] | 0.688 [0.638, 0.734] | 0.540 [0.484, 0.593] |
| small ResNet, mean pool | 0.536 [0.488, 0.588] | 0.520 [0.462, 0.584] | 0.571 [0.481, 0.662] | 0.732 [0.684, 0.781] | 0.608 [0.556, 0.658] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 77 | 96 | 35 | 42 |
| small ResNet, mean pool | 90 | 83 | 33 | 44 |
