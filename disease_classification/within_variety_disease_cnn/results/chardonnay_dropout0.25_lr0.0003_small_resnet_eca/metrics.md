# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.544 [0.508, 0.580] | 0.574 [0.525, 0.623] | 0.516 [0.469, 0.570] | 0.530 [0.496, 0.565] | 0.551 [0.512, 0.586] |
| small ResNet + ECA, mean pool | 0.560 [0.528, 0.592] | 0.566 [0.525, 0.607] | 0.555 [0.508, 0.602] | 0.548 [0.516, 0.581] | 0.556 [0.527, 0.588] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70 | 52 | 62 | 66 |
| small ResNet + ECA, mean pool | 69 | 53 | 57 | 71 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.624 [0.576, 0.668] | 0.466 [0.375, 0.545] | 0.710 [0.654, 0.765] | 0.466 [0.400, 0.529] | 0.466 [0.391, 0.530] |
| small ResNet + ECA, mean pool | 0.600 [0.548, 0.652] | 0.455 [0.364, 0.545] | 0.679 [0.617, 0.741] | 0.435 [0.367, 0.505] | 0.444 [0.371, 0.513] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 41 | 47 | 47 | 115 |
| small ResNet + ECA, mean pool | 40 | 48 | 52 | 110 |
