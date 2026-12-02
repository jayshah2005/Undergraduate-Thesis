# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.536 [0.496, 0.577] | 0.607 [0.551, 0.664] | 0.482 [0.426, 0.539] | 0.471 [0.435, 0.507] | 0.531 [0.490, 0.571] |
| small ResNet + CBAM, mean pool | 0.565 [0.556, 0.569] | 0.467 [0.467, 0.467] | 0.638 [0.624, 0.645] | 0.495 [0.485, 0.500] | 0.481 [0.476, 0.483] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 65 | 42 | 73 | 68 |
| small ResNet + CBAM, mean pool | 50 | 57 | 51 | 90 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.492 [0.444, 0.540] | 0.363 [0.296, 0.430] | 0.646 [0.566, 0.726] | 0.551 [0.482, 0.622] | 0.438 [0.371, 0.500] |
| small ResNet + CBAM, mean pool | 0.472 [0.439, 0.508] | 0.348 [0.304, 0.393] | 0.619 [0.566, 0.673] | 0.522 [0.475, 0.573] | 0.418 [0.369, 0.465] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 49 | 86 | 40 | 73 |
| small ResNet + CBAM, mean pool | 47 | 88 | 43 | 70 |
