# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 [0.536, 0.584] | 0.484 [0.459, 0.508] | 0.633 [0.594, 0.672] | 0.557 [0.527, 0.585] | 0.518 [0.496, 0.541] |
| small ResNet, mean pool | 0.564 [0.540, 0.592] | 0.615 [0.582, 0.639] | 0.516 [0.476, 0.562] | 0.547 [0.524, 0.574] | 0.579 [0.556, 0.602] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 59 | 63 | 47 | 81 |
| small ResNet, mean pool | 75 | 47 | 62 | 66 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.624 [0.576, 0.672] | 0.364 [0.273, 0.455] | 0.765 [0.710, 0.827] | 0.457 [0.371, 0.542] | 0.405 [0.320, 0.482] |
| small ResNet, mean pool | 0.592 [0.552, 0.636] | 0.341 [0.250, 0.420] | 0.728 [0.679, 0.778] | 0.405 [0.333, 0.479] | 0.370 [0.289, 0.446] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 32 | 56 | 38 | 124 |
| small ResNet, mean pool | 30 | 58 | 44 | 118 |
