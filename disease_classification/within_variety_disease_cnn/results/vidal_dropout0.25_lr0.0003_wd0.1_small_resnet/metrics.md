# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.324 [0.292, 0.360] | 0.615 [0.538, 0.692] | 0.290 [0.254, 0.330] | 0.091 [0.079, 0.103] | 0.159 [0.137, 0.180] |
| small ResNet, mean pool | 0.472 [0.428, 0.512] | 0.385 [0.269, 0.500] | 0.482 [0.438, 0.527] | 0.079 [0.056, 0.102] | 0.132 [0.092, 0.170] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 16 | 10 | 159 | 65 |
| small ResNet, mean pool | 10 | 16 | 116 | 108 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.508 [0.460, 0.552] | 0.486 [0.434, 0.538] | 0.558 [0.468, 0.649] | 0.712 [0.664, 0.760] | 0.577 [0.527, 0.623] |
| small ResNet, mean pool | 0.496 [0.452, 0.536] | 0.480 [0.428, 0.526] | 0.532 [0.455, 0.610] | 0.697 [0.653, 0.741] | 0.568 [0.523, 0.609] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 84 | 89 | 34 | 43 |
| small ResNet, mean pool | 83 | 90 | 36 | 41 |
