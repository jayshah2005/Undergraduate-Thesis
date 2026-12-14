# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.565 [0.540, 0.593] | 0.542 [0.505, 0.589] | 0.582 [0.546, 0.617] | 0.496 [0.468, 0.526] | 0.518 [0.486, 0.550] |
| small ResNet, mean pool | 0.581 [0.556, 0.605] | 0.542 [0.505, 0.589] | 0.610 [0.582, 0.631] | 0.513 [0.487, 0.540] | 0.527 [0.498, 0.562] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58 | 49 | 59 | 82 |
| small ResNet, mean pool | 58 | 49 | 55 | 86 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.472 [0.431, 0.512] | 0.348 [0.296, 0.400] | 0.619 [0.558, 0.681] | 0.522 [0.468, 0.581] | 0.418 [0.367, 0.470] |
| small ResNet, mean pool | 0.520 [0.480, 0.560] | 0.593 [0.541, 0.644] | 0.434 [0.381, 0.487] | 0.556 [0.521, 0.589] | 0.573 [0.533, 0.613] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 47 | 88 | 43 | 70 |
| small ResNet, mean pool | 80 | 55 | 64 | 49 |
