# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.564 [0.524, 0.600] | 0.475 [0.418, 0.533] | 0.648 [0.594, 0.703] | 0.563 [0.515, 0.609] | 0.516 [0.463, 0.562] |
| CNN, mean pool | 0.564 [0.524, 0.604] | 0.541 [0.484, 0.590] | 0.586 [0.523, 0.648] | 0.555 [0.512, 0.600] | 0.548 [0.504, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58 | 64 | 45 | 83 |
| CNN, mean pool | 66 | 56 | 53 | 75 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.648 [0.600, 0.696] | 0.432 [0.352, 0.523] | 0.765 [0.704, 0.827] | 0.500 [0.421, 0.583] | 0.463 [0.385, 0.539] |
| CNN, mean pool | 0.636 [0.576, 0.688] | 0.489 [0.398, 0.580] | 0.716 [0.648, 0.784] | 0.483 [0.405, 0.562] | 0.486 [0.407, 0.559] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38 | 50 | 38 | 124 |
| CNN, mean pool | 43 | 45 | 46 | 116 |
