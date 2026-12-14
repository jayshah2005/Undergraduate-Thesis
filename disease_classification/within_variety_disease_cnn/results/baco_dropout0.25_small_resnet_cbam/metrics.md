# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.573 [0.544, 0.601] | 0.570 [0.523, 0.617] | 0.574 [0.539, 0.610] | 0.504 [0.476, 0.534] | 0.535 [0.502, 0.573] |
| small ResNet + CBAM, mean pool | 0.565 [0.540, 0.589] | 0.505 [0.477, 0.542] | 0.610 [0.574, 0.645] | 0.495 [0.469, 0.523] | 0.500 [0.477, 0.530] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 61 | 46 | 60 | 81 |
| small ResNet + CBAM, mean pool | 54 | 53 | 55 | 86 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.524 [0.484, 0.560] | 0.585 [0.533, 0.637] | 0.451 [0.389, 0.513] | 0.560 [0.526, 0.594] | 0.572 [0.534, 0.610] |
| small ResNet + CBAM, mean pool | 0.480 [0.435, 0.524] | 0.341 [0.274, 0.400] | 0.646 [0.584, 0.708] | 0.535 [0.469, 0.600] | 0.416 [0.350, 0.475] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 79 | 56 | 62 | 51 |
| small ResNet + CBAM, mean pool | 46 | 89 | 40 | 73 |
