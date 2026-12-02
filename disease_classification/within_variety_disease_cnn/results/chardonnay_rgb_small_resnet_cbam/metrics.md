# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.560 [0.528, 0.596] | 0.402 [0.360, 0.459] | 0.711 [0.664, 0.758] | 0.570 [0.522, 0.618] | 0.471 [0.427, 0.521] |
| small ResNet + CBAM, mean pool | 0.568 [0.520, 0.616] | 0.451 [0.385, 0.516] | 0.680 [0.617, 0.742] | 0.573 [0.511, 0.635] | 0.505 [0.444, 0.562] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 49 | 73 | 37 | 91 |
| small ResNet + CBAM, mean pool | 55 | 67 | 41 | 87 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.632 [0.576, 0.680] | 0.466 [0.375, 0.557] | 0.722 [0.660, 0.784] | 0.477 [0.400, 0.553] | 0.471 [0.395, 0.544] |
| small ResNet + CBAM, mean pool | 0.652 [0.600, 0.700] | 0.466 [0.375, 0.557] | 0.753 [0.685, 0.815] | 0.506 [0.426, 0.588] | 0.485 [0.405, 0.565] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 41 | 47 | 45 | 117 |
| small ResNet + CBAM, mean pool | 41 | 47 | 40 | 122 |
