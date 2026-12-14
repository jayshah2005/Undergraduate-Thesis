# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.427 [0.391, 0.464] | 0.383 [0.327, 0.439] | 0.461 [0.411, 0.504] | 0.350 [0.310, 0.388] | 0.366 [0.320, 0.411] |
| CNN, mean pool | 0.431 [0.395, 0.468] | 0.178 [0.131, 0.234] | 0.624 [0.574, 0.674] | 0.264 [0.203, 0.329] | 0.212 [0.157, 0.272] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41 | 66 | 76 | 65 |
| CNN, mean pool | 19 | 88 | 53 | 88 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.508 [0.464, 0.556] | 0.333 [0.274, 0.393] | 0.717 [0.646, 0.788] | 0.584 [0.511, 0.663] | 0.425 [0.366, 0.486] |
| CNN, mean pool | 0.524 [0.476, 0.573] | 0.378 [0.311, 0.444] | 0.699 [0.628, 0.770] | 0.600 [0.532, 0.674] | 0.464 [0.400, 0.526] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 45 | 90 | 32 | 81 |
| CNN, mean pool | 51 | 84 | 34 | 79 |
