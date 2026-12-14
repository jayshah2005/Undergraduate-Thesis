# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.423 [0.387, 0.460] | 0.327 [0.280, 0.383] | 0.496 [0.447, 0.546] | 0.330 [0.288, 0.373] | 0.329 [0.283, 0.374] |
| small ResNet, mean pool | 0.532 [0.496, 0.569] | 0.411 [0.364, 0.458] | 0.624 [0.574, 0.674] | 0.454 [0.408, 0.500] | 0.431 [0.386, 0.473] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 35 | 72 | 71 | 70 |
| small ResNet, mean pool | 44 | 63 | 53 | 88 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.512 [0.468, 0.560] | 0.385 [0.326, 0.444] | 0.664 [0.593, 0.735] | 0.578 [0.515, 0.645] | 0.462 [0.402, 0.520] |
| small ResNet, mean pool | 0.540 [0.492, 0.593] | 0.444 [0.385, 0.511] | 0.655 [0.584, 0.726] | 0.606 [0.545, 0.673] | 0.513 [0.455, 0.576] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 52 | 83 | 38 | 75 |
| small ResNet, mean pool | 60 | 75 | 39 | 74 |
