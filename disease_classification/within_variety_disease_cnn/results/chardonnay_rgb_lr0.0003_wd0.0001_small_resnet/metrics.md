# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.580 [0.540, 0.616] | 0.475 [0.418, 0.533] | 0.680 [0.625, 0.727] | 0.586 [0.537, 0.634] | 0.525 [0.477, 0.573] |
| small ResNet, mean pool | 0.580 [0.540, 0.620] | 0.484 [0.426, 0.541] | 0.672 [0.609, 0.727] | 0.584 [0.535, 0.635] | 0.529 [0.480, 0.578] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58 | 64 | 41 | 87 |
| small ResNet, mean pool | 59 | 63 | 42 | 86 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.640 [0.592, 0.688] | 0.466 [0.386, 0.545] | 0.735 [0.673, 0.796] | 0.488 [0.419, 0.565] | 0.477 [0.408, 0.545] |
| small ResNet, mean pool | 0.632 [0.580, 0.680] | 0.568 [0.477, 0.659] | 0.667 [0.605, 0.728] | 0.481 [0.422, 0.542] | 0.521 [0.456, 0.583] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 41 | 47 | 43 | 119 |
| small ResNet, mean pool | 50 | 38 | 54 | 108 |
