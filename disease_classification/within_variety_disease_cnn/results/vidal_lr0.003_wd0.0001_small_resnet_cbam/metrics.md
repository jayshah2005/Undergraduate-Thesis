# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.440 [0.396, 0.488] | 0.385 [0.269, 0.538] | 0.446 [0.397, 0.496] | 0.075 [0.052, 0.100] | 0.125 [0.086, 0.167] |
| small ResNet + CBAM, mean pool | 0.376 [0.340, 0.412] | 0.538 [0.423, 0.655] | 0.357 [0.317, 0.397] | 0.089 [0.070, 0.110] | 0.152 [0.120, 0.188] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 10 | 16 | 124 | 100 |
| small ResNet + CBAM, mean pool | 14 | 12 | 144 | 80 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.504 [0.460, 0.548] | 0.497 [0.445, 0.549] | 0.519 [0.455, 0.584] | 0.699 [0.661, 0.737] | 0.581 [0.534, 0.625] |
| small ResNet + CBAM, mean pool | 0.508 [0.464, 0.548] | 0.503 [0.451, 0.555] | 0.519 [0.455, 0.584] | 0.702 [0.664, 0.735] | 0.586 [0.540, 0.627] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 86 | 87 | 37 | 40 |
| small ResNet + CBAM, mean pool | 87 | 86 | 37 | 40 |
