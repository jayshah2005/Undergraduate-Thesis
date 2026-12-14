# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.573 [0.540, 0.605] | 0.589 [0.542, 0.645] | 0.560 [0.518, 0.603] | 0.504 [0.472, 0.537] | 0.543 [0.509, 0.583] |
| small ResNet, mean pool | 0.520 [0.484, 0.560] | 0.411 [0.355, 0.467] | 0.603 [0.553, 0.652] | 0.440 [0.396, 0.489] | 0.425 [0.378, 0.470] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 63 | 44 | 62 | 79 |
| small ResNet, mean pool | 44 | 63 | 56 | 85 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.500 [0.452, 0.548] | 0.370 [0.311, 0.430] | 0.655 [0.575, 0.735] | 0.562 [0.494, 0.633] | 0.446 [0.384, 0.507] |
| small ResNet, mean pool | 0.500 [0.464, 0.536] | 0.585 [0.533, 0.637] | 0.398 [0.345, 0.460] | 0.537 [0.507, 0.569] | 0.560 [0.522, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 50 | 85 | 39 | 74 |
| small ResNet, mean pool | 79 | 56 | 68 | 45 |
