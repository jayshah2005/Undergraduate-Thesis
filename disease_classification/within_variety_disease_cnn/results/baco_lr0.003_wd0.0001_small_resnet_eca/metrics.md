# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.565 [0.552, 0.577] | 0.477 [0.467, 0.495] | 0.631 [0.610, 0.645] | 0.495 [0.481, 0.510] | 0.486 [0.474, 0.502] |
| small ResNet + ECA, mean pool | 0.548 [0.516, 0.581] | 0.514 [0.477, 0.551] | 0.574 [0.525, 0.617] | 0.478 [0.445, 0.513] | 0.495 [0.466, 0.529] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 51 | 56 | 52 | 89 |
| small ResNet + ECA, mean pool | 55 | 52 | 60 | 81 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.492 [0.448, 0.540] | 0.548 [0.489, 0.615] | 0.425 [0.354, 0.496] | 0.532 [0.492, 0.574] | 0.540 [0.491, 0.589] |
| small ResNet + ECA, mean pool | 0.516 [0.468, 0.565] | 0.400 [0.326, 0.467] | 0.655 [0.593, 0.717] | 0.581 [0.516, 0.641] | 0.474 [0.406, 0.536] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 74 | 61 | 65 | 48 |
| small ResNet + ECA, mean pool | 54 | 81 | 39 | 74 |
