# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.565 [0.528, 0.605] | 0.486 [0.430, 0.551] | 0.624 [0.574, 0.674] | 0.495 [0.450, 0.542] | 0.491 [0.442, 0.540] |
| small ResNet, mean pool | 0.593 [0.556, 0.629] | 0.570 [0.514, 0.626] | 0.610 [0.560, 0.660] | 0.526 [0.486, 0.568] | 0.547 [0.502, 0.590] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 52 | 55 | 53 | 88 |
| small ResNet, mean pool | 61 | 46 | 55 | 86 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.492 [0.452, 0.536] | 0.422 [0.363, 0.481] | 0.575 [0.513, 0.637] | 0.543 [0.495, 0.593] | 0.475 [0.421, 0.527] |
| small ResNet, mean pool | 0.528 [0.472, 0.581] | 0.637 [0.563, 0.711] | 0.398 [0.319, 0.478] | 0.558 [0.513, 0.601] | 0.595 [0.541, 0.648] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57 | 78 | 48 | 65 |
| small ResNet, mean pool | 86 | 49 | 68 | 45 |
