# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.516 [0.488, 0.540] | 0.495 [0.467, 0.523] | 0.532 [0.489, 0.574] | 0.445 [0.419, 0.471] | 0.469 [0.446, 0.493] |
| small ResNet, mean pool | 0.581 [0.569, 0.593] | 0.729 [0.720, 0.748] | 0.468 [0.447, 0.482] | 0.510 [0.500, 0.520] | 0.600 [0.590, 0.613] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53 | 54 | 66 | 75 |
| small ResNet, mean pool | 78 | 29 | 75 | 66 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.528 [0.484, 0.577] | 0.407 [0.348, 0.467] | 0.673 [0.602, 0.743] | 0.598 [0.539, 0.663] | 0.485 [0.429, 0.540] |
| small ResNet, mean pool | 0.524 [0.476, 0.573] | 0.407 [0.348, 0.474] | 0.664 [0.593, 0.735] | 0.591 [0.528, 0.659] | 0.482 [0.425, 0.543] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 55 | 80 | 37 | 76 |
| small ResNet, mean pool | 55 | 80 | 38 | 75 |
