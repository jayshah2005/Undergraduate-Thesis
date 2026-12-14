# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.560 [0.536, 0.585] | 0.514 [0.477, 0.551] | 0.596 [0.560, 0.624] | 0.491 [0.465, 0.518] | 0.502 [0.475, 0.532] |
| small ResNet, mean pool | 0.452 [0.427, 0.476] | 0.551 [0.523, 0.579] | 0.376 [0.340, 0.411] | 0.401 [0.384, 0.421] | 0.465 [0.444, 0.484] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55 | 52 | 57 | 84 |
| small ResNet, mean pool | 59 | 48 | 88 | 53 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.504 [0.452, 0.556] | 0.400 [0.333, 0.474] | 0.628 [0.549, 0.708] | 0.562 [0.495, 0.628] | 0.468 [0.405, 0.533] |
| small ResNet, mean pool | 0.516 [0.468, 0.565] | 0.415 [0.348, 0.481] | 0.637 [0.566, 0.708] | 0.577 [0.516, 0.641] | 0.483 [0.422, 0.545] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54 | 81 | 42 | 71 |
| small ResNet, mean pool | 56 | 79 | 41 | 72 |
