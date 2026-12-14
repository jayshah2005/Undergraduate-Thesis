# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.569 [0.552, 0.585] | 0.495 [0.467, 0.523] | 0.624 [0.603, 0.645] | 0.500 [0.481, 0.519] | 0.498 [0.477, 0.521] |
| small ResNet, mean pool | 0.536 [0.504, 0.565] | 0.467 [0.430, 0.505] | 0.589 [0.546, 0.631] | 0.463 [0.429, 0.495] | 0.465 [0.431, 0.500] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53 | 54 | 53 | 88 |
| small ResNet, mean pool | 50 | 57 | 58 | 83 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.516 [0.472, 0.565] | 0.511 [0.452, 0.578] | 0.522 [0.451, 0.584] | 0.561 [0.515, 0.608] | 0.535 [0.482, 0.586] |
| small ResNet, mean pool | 0.496 [0.460, 0.532] | 0.407 [0.356, 0.459] | 0.602 [0.549, 0.655] | 0.550 [0.505, 0.594] | 0.468 [0.420, 0.515] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 69 | 66 | 54 | 59 |
| small ResNet, mean pool | 55 | 80 | 45 | 68 |
