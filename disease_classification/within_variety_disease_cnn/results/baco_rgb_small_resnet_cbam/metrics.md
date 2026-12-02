# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.460 [0.419, 0.500] | 0.421 [0.355, 0.486] | 0.489 [0.440, 0.546] | 0.385 [0.340, 0.426] | 0.402 [0.349, 0.452] |
| small ResNet + CBAM, mean pool | 0.492 [0.452, 0.532] | 0.383 [0.318, 0.449] | 0.574 [0.525, 0.624] | 0.406 [0.354, 0.457] | 0.394 [0.340, 0.447] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 45 | 62 | 72 | 69 |
| small ResNet + CBAM, mean pool | 41 | 66 | 60 | 81 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.492 [0.448, 0.536] | 0.348 [0.296, 0.407] | 0.664 [0.602, 0.735] | 0.553 [0.489, 0.618] | 0.427 [0.370, 0.484] |
| small ResNet + CBAM, mean pool | 0.520 [0.476, 0.569] | 0.541 [0.489, 0.600] | 0.496 [0.425, 0.566] | 0.562 [0.519, 0.608] | 0.551 [0.508, 0.598] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 47 | 88 | 38 | 75 |
| small ResNet + CBAM, mean pool | 73 | 62 | 57 | 56 |
