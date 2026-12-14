# Disease CNN: small ResNet, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.508 [0.464, 0.552] | 0.299 [0.234, 0.364] | 0.667 [0.610, 0.723] | 0.405 [0.333, 0.474] | 0.344 [0.276, 0.408] |
| small ResNet, mean pool | 0.565 [0.536, 0.597] | 0.206 [0.159, 0.252] | 0.837 [0.794, 0.872] | 0.489 [0.409, 0.575] | 0.289 [0.231, 0.346] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 32 | 75 | 47 | 94 |
| small ResNet, mean pool | 22 | 85 | 23 | 118 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.504, 0.601] | 0.578 [0.511, 0.644] | 0.522 [0.451, 0.593] | 0.591 [0.545, 0.638] | 0.584 [0.535, 0.633] |
| small ResNet, mean pool | 0.524 [0.468, 0.581] | 0.481 [0.407, 0.556] | 0.575 [0.487, 0.664] | 0.575 [0.513, 0.637] | 0.524 [0.459, 0.587] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 78 | 57 | 54 | 59 |
| small ResNet, mean pool | 65 | 70 | 48 | 65 |
