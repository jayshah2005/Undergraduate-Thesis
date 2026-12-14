# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.556 [0.540, 0.573] | 0.477 [0.467, 0.495] | 0.617 [0.589, 0.638] | 0.486 [0.467, 0.505] | 0.481 [0.467, 0.498] |
| small ResNet, mean pool | 0.556 [0.532, 0.577] | 0.729 [0.720, 0.748] | 0.426 [0.390, 0.461] | 0.491 [0.473, 0.506] | 0.586 [0.572, 0.603] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51 | 56 | 54 | 87 |
| small ResNet, mean pool | 78 | 29 | 81 | 60 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.512 [0.468, 0.560] | 0.378 [0.319, 0.444] | 0.673 [0.602, 0.743] | 0.580 [0.516, 0.649] | 0.457 [0.396, 0.519] |
| small ResNet, mean pool | 0.520 [0.476, 0.569] | 0.407 [0.348, 0.474] | 0.655 [0.584, 0.726] | 0.585 [0.526, 0.652] | 0.480 [0.421, 0.537] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51 | 84 | 37 | 76 |
| small ResNet, mean pool | 55 | 80 | 39 | 74 |
