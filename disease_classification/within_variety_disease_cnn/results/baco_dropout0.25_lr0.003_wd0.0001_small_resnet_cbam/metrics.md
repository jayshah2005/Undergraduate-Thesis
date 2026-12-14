# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.560 [0.536, 0.585] | 0.533 [0.495, 0.579] | 0.582 [0.553, 0.617] | 0.491 [0.466, 0.518] | 0.511 [0.482, 0.545] |
| small ResNet + CBAM, mean pool | 0.577 [0.540, 0.613] | 0.570 [0.514, 0.626] | 0.582 [0.539, 0.624] | 0.508 [0.472, 0.545] | 0.537 [0.493, 0.580] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 57 | 50 | 59 | 82 |
| small ResNet + CBAM, mean pool | 61 | 46 | 59 | 82 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.496 [0.452, 0.540] | 0.415 [0.348, 0.481] | 0.593 [0.531, 0.655] | 0.549 [0.495, 0.600] | 0.473 [0.415, 0.528] |
| small ResNet + CBAM, mean pool | 0.504 [0.456, 0.552] | 0.452 [0.393, 0.519] | 0.566 [0.487, 0.637] | 0.555 [0.500, 0.608] | 0.498 [0.444, 0.551] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 56 | 79 | 46 | 67 |
| small ResNet + CBAM, mean pool | 61 | 74 | 49 | 64 |
