# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.564 [0.528, 0.600] | 0.566 [0.516, 0.615] | 0.562 [0.508, 0.617] | 0.552 [0.516, 0.589] | 0.559 [0.521, 0.595] |
| small ResNet, mean pool | 0.572 [0.548, 0.596] | 0.500 [0.467, 0.533] | 0.641 [0.602, 0.672] | 0.570 [0.541, 0.598] | 0.533 [0.505, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 69 | 53 | 56 | 72 |
| small ResNet, mean pool | 61 | 61 | 46 | 82 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.604 [0.556, 0.648] | 0.443 [0.352, 0.523] | 0.691 [0.636, 0.747] | 0.438 [0.370, 0.500] | 0.441 [0.366, 0.505] |
| small ResNet, mean pool | 0.604 [0.552, 0.656] | 0.477 [0.386, 0.568] | 0.673 [0.605, 0.741] | 0.442 [0.374, 0.510] | 0.459 [0.385, 0.525] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 39 | 49 | 50 | 112 |
| small ResNet, mean pool | 42 | 46 | 53 | 109 |
