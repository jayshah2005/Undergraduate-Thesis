# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.564 [0.536, 0.592] | 0.607 [0.574, 0.639] | 0.523 [0.484, 0.570] | 0.548 [0.522, 0.576] | 0.576 [0.548, 0.599] |
| CNN, mean pool | 0.552 [0.516, 0.584] | 0.574 [0.533, 0.615] | 0.531 [0.477, 0.586] | 0.538 [0.504, 0.573] | 0.556 [0.526, 0.587] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 74 | 48 | 61 | 67 |
| CNN, mean pool | 70 | 52 | 60 | 68 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.580 [0.536, 0.624] | 0.386 [0.295, 0.466] | 0.685 [0.636, 0.735] | 0.400 [0.333, 0.463] | 0.393 [0.320, 0.460] |
| CNN, mean pool | 0.560 [0.508, 0.608] | 0.455 [0.352, 0.545] | 0.617 [0.562, 0.673] | 0.392 [0.327, 0.451] | 0.421 [0.344, 0.488] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 34 | 54 | 51 | 111 |
| CNN, mean pool | 40 | 48 | 62 | 100 |
