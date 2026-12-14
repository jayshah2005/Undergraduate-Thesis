# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.580 [0.548, 0.612] | 0.459 [0.410, 0.508] | 0.695 [0.648, 0.734] | 0.589 [0.546, 0.632] | 0.516 [0.469, 0.559] |
| CNN, mean pool | 0.560 [0.524, 0.596] | 0.590 [0.541, 0.639] | 0.531 [0.484, 0.586] | 0.545 [0.512, 0.580] | 0.567 [0.530, 0.602] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 56 | 66 | 39 | 89 |
| CNN, mean pool | 72 | 50 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.644 [0.592, 0.692] | 0.455 [0.375, 0.545] | 0.747 [0.685, 0.809] | 0.494 [0.417, 0.574] | 0.473 [0.397, 0.545] |
| CNN, mean pool | 0.636 [0.584, 0.688] | 0.500 [0.409, 0.591] | 0.710 [0.648, 0.778] | 0.484 [0.413, 0.557] | 0.492 [0.418, 0.565] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40 | 48 | 41 | 121 |
| CNN, mean pool | 44 | 44 | 47 | 115 |
