# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.565 [0.544, 0.585] | 0.495 [0.467, 0.533] | 0.617 [0.589, 0.638] | 0.495 [0.473, 0.518] | 0.495 [0.474, 0.523] |
| small ResNet + ECA, mean pool | 0.565 [0.540, 0.589] | 0.430 [0.383, 0.467] | 0.667 [0.638, 0.695] | 0.495 [0.461, 0.527] | 0.460 [0.421, 0.493] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 53 | 54 | 54 | 87 |
| small ResNet + ECA, mean pool | 46 | 61 | 47 | 94 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.544 [0.496, 0.593] | 0.481 [0.415, 0.548] | 0.619 [0.540, 0.690] | 0.602 [0.546, 0.660] | 0.535 [0.479, 0.590] |
| small ResNet + ECA, mean pool | 0.476 [0.431, 0.520] | 0.378 [0.319, 0.437] | 0.593 [0.531, 0.655] | 0.526 [0.469, 0.582] | 0.440 [0.384, 0.494] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 65 | 70 | 43 | 70 |
| small ResNet + ECA, mean pool | 51 | 84 | 46 | 67 |
