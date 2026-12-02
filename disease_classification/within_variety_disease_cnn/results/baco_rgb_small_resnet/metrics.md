# Disease CNN: small ResNet, Baco, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.565 [0.536, 0.593] | 0.542 [0.505, 0.589] | 0.582 [0.546, 0.617] | 0.496 [0.466, 0.525] | 0.518 [0.484, 0.551] |
| small ResNet, mean pool | 0.569 [0.552, 0.585] | 0.486 [0.467, 0.514] | 0.631 [0.610, 0.645] | 0.500 [0.481, 0.519] | 0.493 [0.476, 0.514] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58 | 49 | 59 | 82 |
| small ResNet, mean pool | 52 | 55 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.524 [0.476, 0.577] | 0.393 [0.326, 0.459] | 0.681 [0.611, 0.752] | 0.596 [0.525, 0.667] | 0.473 [0.410, 0.538] |
| small ResNet, mean pool | 0.540 [0.488, 0.593] | 0.444 [0.370, 0.519] | 0.655 [0.575, 0.726] | 0.606 [0.541, 0.674] | 0.513 [0.445, 0.577] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53 | 82 | 36 | 77 |
| small ResNet, mean pool | 60 | 75 | 39 | 74 |
