# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.581 [0.556, 0.605] | 0.664 [0.626, 0.701] | 0.518 [0.489, 0.546] | 0.511 [0.489, 0.531] | 0.577 [0.551, 0.601] |
| small ResNet, mean pool | 0.573 [0.540, 0.605] | 0.551 [0.504, 0.607] | 0.589 [0.553, 0.624] | 0.504 [0.472, 0.537] | 0.527 [0.486, 0.567] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 71 | 36 | 68 | 73 |
| small ResNet, mean pool | 59 | 48 | 58 | 83 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.512 [0.472, 0.552] | 0.378 [0.326, 0.430] | 0.673 [0.611, 0.735] | 0.580 [0.522, 0.639] | 0.457 [0.404, 0.509] |
| small ResNet, mean pool | 0.472 [0.423, 0.520] | 0.430 [0.363, 0.496] | 0.522 [0.451, 0.593] | 0.518 [0.462, 0.574] | 0.470 [0.409, 0.525] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51 | 84 | 37 | 76 |
| small ResNet, mean pool | 58 | 77 | 54 | 59 |
