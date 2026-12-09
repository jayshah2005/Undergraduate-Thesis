# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.581 [0.556, 0.605] | 0.664 [0.626, 0.701] | 0.518 [0.489, 0.546] | 0.511 [0.489, 0.532] | 0.577 [0.551, 0.602] |
| small ResNet + CBAM, mean pool | 0.589 [0.565, 0.613] | 0.664 [0.617, 0.701] | 0.532 [0.496, 0.567] | 0.518 [0.496, 0.542] | 0.582 [0.554, 0.607] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 71 | 36 | 68 | 73 |
| small ResNet + CBAM, mean pool | 71 | 36 | 66 | 75 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.488 [0.456, 0.520] | 0.519 [0.474, 0.563] | 0.451 [0.398, 0.496] | 0.530 [0.500, 0.562] | 0.524 [0.488, 0.561] |
| small ResNet + CBAM, mean pool | 0.512 [0.460, 0.565] | 0.444 [0.378, 0.519] | 0.593 [0.513, 0.673] | 0.566 [0.505, 0.626] | 0.498 [0.437, 0.558] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 70 | 65 | 62 | 51 |
| small ResNet + CBAM, mean pool | 60 | 75 | 46 | 67 |
