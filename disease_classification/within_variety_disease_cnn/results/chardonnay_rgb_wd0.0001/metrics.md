# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.584 [0.544, 0.624] | 0.459 [0.402, 0.516] | 0.703 [0.648, 0.758] | 0.596 [0.541, 0.648] | 0.519 [0.464, 0.567] |
| CNN, mean pool | 0.556 [0.512, 0.600] | 0.475 [0.410, 0.533] | 0.633 [0.570, 0.695] | 0.552 [0.500, 0.606] | 0.511 [0.457, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 56 | 66 | 38 | 90 |
| CNN, mean pool | 58 | 64 | 47 | 81 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.652 [0.596, 0.704] | 0.489 [0.398, 0.580] | 0.741 [0.679, 0.802] | 0.506 [0.427, 0.587] | 0.497 [0.418, 0.573] |
| CNN, mean pool | 0.632 [0.576, 0.684] | 0.523 [0.432, 0.625] | 0.691 [0.623, 0.759] | 0.479 [0.411, 0.551] | 0.500 [0.428, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 45 | 42 | 120 |
| CNN, mean pool | 46 | 42 | 50 | 112 |
