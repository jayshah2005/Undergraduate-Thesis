# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.528 [0.492, 0.564] | 0.566 [0.516, 0.615] | 0.492 [0.438, 0.547] | 0.515 [0.481, 0.549] | 0.539 [0.502, 0.575] |
| small ResNet, mean pool | 0.560 [0.528, 0.588] | 0.582 [0.541, 0.615] | 0.539 [0.492, 0.586] | 0.546 [0.515, 0.575] | 0.563 [0.532, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 69 | 53 | 65 | 63 |
| small ResNet, mean pool | 71 | 51 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.552 [0.500, 0.604] | 0.443 [0.352, 0.523] | 0.611 [0.549, 0.679] | 0.382 [0.323, 0.443] | 0.411 [0.340, 0.476] |
| small ResNet, mean pool | 0.556 [0.504, 0.608] | 0.523 [0.432, 0.602] | 0.574 [0.512, 0.642] | 0.400 [0.345, 0.456] | 0.453 [0.386, 0.513] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 39 | 49 | 63 | 99 |
| small ResNet, mean pool | 46 | 42 | 69 | 93 |
