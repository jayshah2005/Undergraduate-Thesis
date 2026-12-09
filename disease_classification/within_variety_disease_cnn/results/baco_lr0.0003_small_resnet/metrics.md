# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.573 [0.540, 0.605] | 0.598 [0.551, 0.654] | 0.553 [0.511, 0.596] | 0.504 [0.472, 0.535] | 0.547 [0.509, 0.584] |
| small ResNet, mean pool | 0.504 [0.464, 0.544] | 0.673 [0.617, 0.729] | 0.376 [0.319, 0.433] | 0.450 [0.420, 0.481] | 0.539 [0.504, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 64 | 43 | 63 | 78 |
| small ResNet, mean pool | 72 | 35 | 88 | 53 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.500 [0.448, 0.548] | 0.378 [0.311, 0.437] | 0.646 [0.566, 0.717] | 0.560 [0.490, 0.629] | 0.451 [0.387, 0.511] |
| small ResNet, mean pool | 0.504 [0.468, 0.540] | 0.556 [0.511, 0.600] | 0.442 [0.389, 0.504] | 0.543 [0.511, 0.577] | 0.549 [0.514, 0.585] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51 | 84 | 40 | 73 |
| small ResNet, mean pool | 75 | 60 | 63 | 50 |
