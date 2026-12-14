# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.573 [0.556, 0.585] | 0.701 [0.673, 0.720] | 0.475 [0.461, 0.482] | 0.503 [0.490, 0.513] | 0.586 [0.569, 0.599] |
| small ResNet, mean pool | 0.565 [0.548, 0.581] | 0.486 [0.467, 0.514] | 0.624 [0.596, 0.645] | 0.495 [0.476, 0.514] | 0.491 [0.474, 0.512] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 75 | 32 | 74 | 67 |
| small ResNet, mean pool | 52 | 55 | 53 | 88 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.524 [0.476, 0.577] | 0.400 [0.341, 0.467] | 0.673 [0.602, 0.743] | 0.593 [0.527, 0.663] | 0.478 [0.416, 0.541] |
| small ResNet, mean pool | 0.528 [0.484, 0.573] | 0.422 [0.363, 0.481] | 0.655 [0.584, 0.726] | 0.594 [0.538, 0.653] | 0.494 [0.440, 0.545] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 54 | 81 | 37 | 76 |
| small ResNet, mean pool | 57 | 78 | 39 | 74 |
