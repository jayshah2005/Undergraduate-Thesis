# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.569 [0.548, 0.589] | 0.495 [0.467, 0.523] | 0.624 [0.596, 0.652] | 0.500 [0.476, 0.524] | 0.498 [0.474, 0.523] |
| small ResNet, mean pool | 0.569 [0.548, 0.589] | 0.486 [0.467, 0.514] | 0.631 [0.603, 0.660] | 0.500 [0.477, 0.525] | 0.493 [0.474, 0.516] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53 | 54 | 53 | 88 |
| small ResNet, mean pool | 52 | 55 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.508, 0.597] | 0.363 [0.304, 0.422] | 0.779 [0.708, 0.841] | 0.662 [0.592, 0.740] | 0.469 [0.406, 0.530] |
| small ResNet, mean pool | 0.532 [0.488, 0.581] | 0.467 [0.400, 0.533] | 0.611 [0.540, 0.673] | 0.589 [0.536, 0.644] | 0.521 [0.462, 0.576] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 49 | 86 | 25 | 88 |
| small ResNet, mean pool | 63 | 72 | 44 | 69 |
