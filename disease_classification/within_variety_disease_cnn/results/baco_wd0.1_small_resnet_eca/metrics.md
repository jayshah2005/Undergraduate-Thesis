# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.609 [0.585, 0.637] | 0.533 [0.486, 0.579] | 0.667 [0.631, 0.702] | 0.548 [0.519, 0.583] | 0.540 [0.505, 0.579] |
| small ResNet + ECA, mean pool | 0.532 [0.496, 0.573] | 0.589 [0.533, 0.645] | 0.489 [0.440, 0.539] | 0.467 [0.434, 0.504] | 0.521 [0.483, 0.561] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 57 | 50 | 47 | 94 |
| small ResNet + ECA, mean pool | 63 | 44 | 72 | 69 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.476 [0.431, 0.524] | 0.370 [0.311, 0.437] | 0.602 [0.531, 0.673] | 0.526 [0.467, 0.588] | 0.435 [0.375, 0.494] |
| small ResNet + ECA, mean pool | 0.508 [0.456, 0.565] | 0.422 [0.348, 0.496] | 0.611 [0.531, 0.690] | 0.564 [0.500, 0.632] | 0.483 [0.413, 0.549] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 50 | 85 | 45 | 68 |
| small ResNet + ECA, mean pool | 57 | 78 | 44 | 69 |
