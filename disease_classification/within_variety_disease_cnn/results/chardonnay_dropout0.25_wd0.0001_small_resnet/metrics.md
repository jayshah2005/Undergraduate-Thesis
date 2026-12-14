# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.572 [0.540, 0.600] | 0.582 [0.541, 0.623] | 0.562 [0.516, 0.609] | 0.559 [0.528, 0.589] | 0.570 [0.538, 0.600] |
| small ResNet, mean pool | 0.544 [0.508, 0.580] | 0.598 [0.557, 0.639] | 0.492 [0.438, 0.555] | 0.529 [0.497, 0.564] | 0.562 [0.529, 0.594] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 71 | 51 | 56 | 72 |
| small ResNet, mean pool | 73 | 49 | 65 | 63 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.620 [0.572, 0.668] | 0.432 [0.341, 0.523] | 0.722 [0.667, 0.778] | 0.458 [0.389, 0.529] | 0.444 [0.366, 0.516] |
| small ResNet, mean pool | 0.548 [0.504, 0.592] | 0.489 [0.398, 0.568] | 0.580 [0.531, 0.630] | 0.387 [0.336, 0.435] | 0.432 [0.368, 0.490] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 38 | 50 | 45 | 117 |
| small ResNet, mean pool | 43 | 45 | 68 | 94 |
