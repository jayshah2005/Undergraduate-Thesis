# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.484 [0.440, 0.528] | 0.234 [0.168, 0.299] | 0.674 [0.617, 0.730] | 0.352 [0.273, 0.427] | 0.281 [0.209, 0.351] |
| small ResNet, mean pool | 0.565 [0.532, 0.597] | 0.215 [0.168, 0.271] | 0.830 [0.787, 0.872] | 0.489 [0.407, 0.581] | 0.299 [0.238, 0.359] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 25 | 82 | 46 | 95 |
| small ResNet, mean pool | 23 | 84 | 24 | 117 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.504, 0.605] | 0.578 [0.511, 0.644] | 0.522 [0.451, 0.593] | 0.591 [0.546, 0.639] | 0.584 [0.536, 0.634] |
| small ResNet, mean pool | 0.516 [0.460, 0.573] | 0.496 [0.422, 0.570] | 0.540 [0.460, 0.620] | 0.563 [0.504, 0.622] | 0.528 [0.461, 0.590] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 78 | 57 | 54 | 59 |
| small ResNet, mean pool | 67 | 68 | 52 | 61 |
