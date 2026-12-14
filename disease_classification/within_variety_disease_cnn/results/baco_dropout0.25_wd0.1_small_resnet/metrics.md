# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.581 [0.552, 0.609] | 0.636 [0.589, 0.682] | 0.539 [0.511, 0.574] | 0.511 [0.485, 0.537] | 0.567 [0.534, 0.598] |
| small ResNet, mean pool | 0.569 [0.548, 0.593] | 0.477 [0.449, 0.505] | 0.638 [0.603, 0.674] | 0.500 [0.475, 0.529] | 0.488 [0.464, 0.514] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 68 | 39 | 65 | 76 |
| small ResNet, mean pool | 51 | 56 | 51 | 90 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.504 [0.472, 0.540] | 0.326 [0.289, 0.370] | 0.717 [0.655, 0.770] | 0.579 [0.523, 0.637] | 0.417 [0.375, 0.463] |
| small ResNet, mean pool | 0.520 [0.472, 0.569] | 0.556 [0.489, 0.630] | 0.478 [0.416, 0.549] | 0.560 [0.515, 0.605] | 0.558 [0.506, 0.610] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44 | 91 | 32 | 81 |
| small ResNet, mean pool | 75 | 60 | 59 | 54 |
