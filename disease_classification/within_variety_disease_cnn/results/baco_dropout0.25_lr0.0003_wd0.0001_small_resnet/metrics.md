# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.577 [0.552, 0.605] | 0.523 [0.486, 0.561] | 0.617 [0.582, 0.652] | 0.509 [0.482, 0.541] | 0.516 [0.486, 0.549] |
| small ResNet, mean pool | 0.577 [0.540, 0.617] | 0.607 [0.542, 0.673] | 0.553 [0.511, 0.603] | 0.508 [0.472, 0.545] | 0.553 [0.507, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 56 | 51 | 54 | 87 |
| small ResNet, mean pool | 65 | 42 | 63 | 78 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.500 [0.456, 0.548] | 0.393 [0.333, 0.452] | 0.628 [0.558, 0.699] | 0.558 [0.500, 0.621] | 0.461 [0.404, 0.519] |
| small ResNet, mean pool | 0.548 [0.504, 0.593] | 0.667 [0.607, 0.726] | 0.407 [0.336, 0.478] | 0.573 [0.537, 0.608] | 0.616 [0.575, 0.658] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 53 | 82 | 42 | 71 |
| small ResNet, mean pool | 90 | 45 | 67 | 46 |
