# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.552 [0.528, 0.577] | 0.393 [0.346, 0.439] | 0.674 [0.652, 0.702] | 0.477 [0.439, 0.512] | 0.431 [0.385, 0.472] |
| CNN, mean pool | 0.552 [0.524, 0.581] | 0.682 [0.636, 0.729] | 0.454 [0.411, 0.496] | 0.487 [0.463, 0.510] | 0.568 [0.538, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 42 | 65 | 46 | 95 |
| CNN, mean pool | 73 | 34 | 77 | 64 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.484 [0.440, 0.528] | 0.304 [0.244, 0.363] | 0.699 [0.628, 0.770] | 0.547 [0.474, 0.625] | 0.390 [0.330, 0.451] |
| CNN, mean pool | 0.484 [0.440, 0.532] | 0.333 [0.281, 0.393] | 0.664 [0.593, 0.735] | 0.542 [0.476, 0.614] | 0.413 [0.356, 0.471] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41 | 94 | 34 | 79 |
| CNN, mean pool | 45 | 90 | 38 | 75 |
