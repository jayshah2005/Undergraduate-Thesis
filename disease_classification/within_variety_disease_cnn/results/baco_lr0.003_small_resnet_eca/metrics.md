# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.552 [0.536, 0.565] | 0.467 [0.467, 0.467] | 0.617 [0.589, 0.638] | 0.481 [0.463, 0.495] | 0.474 [0.465, 0.481] |
| small ResNet + ECA, mean pool | 0.569 [0.532, 0.605] | 0.626 [0.579, 0.673] | 0.525 [0.475, 0.574] | 0.500 [0.468, 0.532] | 0.556 [0.520, 0.592] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 50 | 57 | 54 | 87 |
| small ResNet + ECA, mean pool | 67 | 40 | 67 | 74 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.516 [0.472, 0.565] | 0.563 [0.504, 0.622] | 0.460 [0.389, 0.522] | 0.555 [0.515, 0.596] | 0.559 [0.511, 0.606] |
| small ResNet + ECA, mean pool | 0.468 [0.423, 0.512] | 0.378 [0.311, 0.444] | 0.575 [0.513, 0.637] | 0.515 [0.457, 0.571] | 0.436 [0.372, 0.496] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 76 | 59 | 61 | 52 |
| small ResNet + ECA, mean pool | 51 | 84 | 48 | 65 |
