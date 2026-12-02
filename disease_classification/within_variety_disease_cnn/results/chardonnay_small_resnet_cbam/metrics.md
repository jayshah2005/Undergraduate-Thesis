# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.560 [0.528, 0.592] | 0.549 [0.516, 0.582] | 0.570 [0.516, 0.617] | 0.549 [0.515, 0.583] | 0.549 [0.519, 0.580] |
| small ResNet + CBAM, mean pool | 0.568 [0.540, 0.596] | 0.508 [0.475, 0.541] | 0.625 [0.578, 0.664] | 0.564 [0.530, 0.596] | 0.534 [0.504, 0.564] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 67 | 55 | 55 | 73 |
| small ResNet + CBAM, mean pool | 62 | 60 | 48 | 80 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.604 [0.556, 0.652] | 0.386 [0.295, 0.477] | 0.722 [0.667, 0.778] | 0.430 [0.357, 0.506] | 0.407 [0.327, 0.480] |
| small ResNet + CBAM, mean pool | 0.600 [0.552, 0.652] | 0.477 [0.386, 0.557] | 0.667 [0.611, 0.728] | 0.438 [0.374, 0.505] | 0.457 [0.386, 0.523] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 34 | 54 | 45 | 117 |
| small ResNet + CBAM, mean pool | 42 | 46 | 54 | 108 |
