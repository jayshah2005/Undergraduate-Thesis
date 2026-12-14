# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.569 [0.540, 0.597] | 0.598 [0.551, 0.645] | 0.546 [0.518, 0.582] | 0.500 [0.472, 0.528] | 0.545 [0.511, 0.581] |
| small ResNet + ECA, mean pool | 0.565 [0.536, 0.593] | 0.514 [0.477, 0.561] | 0.603 [0.567, 0.638] | 0.495 [0.466, 0.526] | 0.505 [0.472, 0.539] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 64 | 43 | 64 | 77 |
| small ResNet + ECA, mean pool | 55 | 52 | 56 | 85 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.496 [0.456, 0.536] | 0.356 [0.304, 0.407] | 0.664 [0.602, 0.726] | 0.558 [0.500, 0.618] | 0.434 [0.378, 0.487] |
| small ResNet + ECA, mean pool | 0.520 [0.476, 0.565] | 0.467 [0.400, 0.533] | 0.584 [0.522, 0.655] | 0.573 [0.522, 0.623] | 0.514 [0.458, 0.568] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 48 | 87 | 38 | 75 |
| small ResNet + ECA, mean pool | 63 | 72 | 47 | 66 |
