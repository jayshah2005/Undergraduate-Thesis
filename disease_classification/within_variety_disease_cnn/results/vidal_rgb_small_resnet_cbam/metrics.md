# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.616 [0.576, 0.656] | 0.385 [0.231, 0.538] | 0.643 [0.603, 0.683] | 0.111 [0.073, 0.152] | 0.172 [0.111, 0.237] |
| small ResNet + CBAM, mean pool | 0.668 [0.636, 0.700] | 0.192 [0.115, 0.269] | 0.723 [0.688, 0.759] | 0.075 [0.045, 0.108] | 0.108 [0.065, 0.156] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10 | 16 | 80 | 144 |
| small ResNet + CBAM, mean pool | 5 | 21 | 62 | 162 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.476 [0.432, 0.524] | 0.416 [0.364, 0.468] | 0.610 [0.519, 0.701] | 0.706 [0.653, 0.762] | 0.524 [0.473, 0.575] |
| small ResNet + CBAM, mean pool | 0.496 [0.452, 0.540] | 0.428 [0.376, 0.480] | 0.649 [0.558, 0.740] | 0.733 [0.677, 0.790] | 0.540 [0.491, 0.588] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 72 | 101 | 30 | 47 |
| small ResNet + CBAM, mean pool | 74 | 99 | 27 | 50 |
