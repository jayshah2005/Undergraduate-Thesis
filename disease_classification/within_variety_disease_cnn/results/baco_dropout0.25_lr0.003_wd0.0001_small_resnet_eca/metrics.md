# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.581 [0.560, 0.601] | 0.673 [0.636, 0.710] | 0.511 [0.489, 0.539] | 0.511 [0.492, 0.529] | 0.581 [0.555, 0.602] |
| small ResNet + ECA, mean pool | 0.585 [0.565, 0.605] | 0.523 [0.486, 0.570] | 0.631 [0.610, 0.645] | 0.519 [0.495, 0.541] | 0.521 [0.493, 0.552] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 72 | 35 | 69 | 72 |
| small ResNet + ECA, mean pool | 56 | 51 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.500 [0.460, 0.540] | 0.415 [0.356, 0.474] | 0.602 [0.540, 0.655] | 0.554 [0.505, 0.602] | 0.475 [0.421, 0.525] |
| small ResNet + ECA, mean pool | 0.512 [0.464, 0.565] | 0.378 [0.311, 0.452] | 0.673 [0.602, 0.744] | 0.580 [0.511, 0.654] | 0.457 [0.389, 0.526] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 56 | 79 | 45 | 68 |
| small ResNet + ECA, mean pool | 51 | 84 | 37 | 76 |
