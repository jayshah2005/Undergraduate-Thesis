# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.572 [0.544, 0.600] | 0.566 [0.533, 0.598] | 0.578 [0.531, 0.625] | 0.561 [0.532, 0.593] | 0.563 [0.534, 0.592] |
| CNN, mean pool | 0.564 [0.532, 0.596] | 0.582 [0.541, 0.615] | 0.547 [0.492, 0.594] | 0.550 [0.519, 0.583] | 0.566 [0.535, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69 | 53 | 54 | 74 |
| CNN, mean pool | 71 | 51 | 58 | 70 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.648 [0.600, 0.696] | 0.489 [0.398, 0.580] | 0.735 [0.679, 0.790] | 0.500 [0.430, 0.571] | 0.494 [0.419, 0.565] |
| CNN, mean pool | 0.596 [0.544, 0.648] | 0.466 [0.375, 0.545] | 0.667 [0.605, 0.728] | 0.432 [0.366, 0.500] | 0.448 [0.374, 0.515] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 45 | 43 | 119 |
| CNN, mean pool | 41 | 47 | 54 | 108 |
