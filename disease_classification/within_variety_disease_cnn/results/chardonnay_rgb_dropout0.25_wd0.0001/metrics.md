# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.564 [0.524, 0.600] | 0.443 [0.385, 0.500] | 0.680 [0.625, 0.727] | 0.568 [0.516, 0.620] | 0.498 [0.444, 0.547] |
| CNN, mean pool | 0.564 [0.524, 0.600] | 0.475 [0.418, 0.533] | 0.648 [0.594, 0.703] | 0.563 [0.515, 0.610] | 0.516 [0.468, 0.561] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 54 | 68 | 41 | 87 |
| CNN, mean pool | 58 | 64 | 45 | 83 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.648 [0.600, 0.696] | 0.443 [0.364, 0.534] | 0.759 [0.698, 0.815] | 0.500 [0.425, 0.580] | 0.470 [0.395, 0.544] |
| CNN, mean pool | 0.628 [0.576, 0.680] | 0.489 [0.398, 0.591] | 0.704 [0.636, 0.772] | 0.473 [0.400, 0.546] | 0.480 [0.400, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 39 | 49 | 39 | 123 |
| CNN, mean pool | 43 | 45 | 48 | 114 |
