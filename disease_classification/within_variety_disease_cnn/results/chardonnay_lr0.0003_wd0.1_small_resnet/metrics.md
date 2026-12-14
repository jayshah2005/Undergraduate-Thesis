# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.572 [0.540, 0.604] | 0.566 [0.525, 0.607] | 0.578 [0.523, 0.625] | 0.561 [0.527, 0.595] | 0.563 [0.530, 0.593] |
| small ResNet, mean pool | 0.564 [0.532, 0.592] | 0.598 [0.565, 0.631] | 0.531 [0.484, 0.578] | 0.549 [0.520, 0.578] | 0.573 [0.543, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 69 | 53 | 54 | 74 |
| small ResNet, mean pool | 73 | 49 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.664 [0.620, 0.708] | 0.409 [0.318, 0.500] | 0.802 [0.753, 0.852] | 0.529 [0.446, 0.613] | 0.462 [0.377, 0.538] |
| small ResNet, mean pool | 0.556 [0.512, 0.600] | 0.364 [0.273, 0.443] | 0.660 [0.611, 0.710] | 0.368 [0.300, 0.432] | 0.366 [0.289, 0.434] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 36 | 52 | 32 | 130 |
| small ResNet, mean pool | 32 | 56 | 55 | 107 |
