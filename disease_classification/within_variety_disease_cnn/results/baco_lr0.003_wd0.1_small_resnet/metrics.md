# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.577 [0.560, 0.593] | 0.505 [0.477, 0.542] | 0.631 [0.610, 0.645] | 0.509 [0.490, 0.528] | 0.507 [0.483, 0.535] |
| small ResNet, mean pool | 0.560 [0.528, 0.593] | 0.495 [0.439, 0.551] | 0.610 [0.567, 0.645] | 0.491 [0.452, 0.528] | 0.493 [0.445, 0.538] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54 | 53 | 52 | 89 |
| small ResNet, mean pool | 53 | 54 | 55 | 86 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.536 [0.488, 0.585] | 0.422 [0.356, 0.496] | 0.673 [0.602, 0.743] | 0.606 [0.543, 0.667] | 0.498 [0.436, 0.559] |
| small ResNet, mean pool | 0.520 [0.468, 0.573] | 0.570 [0.504, 0.637] | 0.460 [0.372, 0.540] | 0.558 [0.511, 0.607] | 0.564 [0.511, 0.618] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57 | 78 | 37 | 76 |
| small ResNet, mean pool | 77 | 58 | 61 | 52 |
