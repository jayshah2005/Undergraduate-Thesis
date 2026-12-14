# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.427 [0.395, 0.464] | 0.374 [0.318, 0.430] | 0.468 [0.426, 0.518] | 0.348 [0.310, 0.388] | 0.360 [0.316, 0.405] |
| CNN, mean pool | 0.452 [0.403, 0.500] | 0.402 [0.336, 0.477] | 0.489 [0.426, 0.553] | 0.374 [0.324, 0.425] | 0.387 [0.332, 0.442] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40 | 67 | 75 | 66 |
| CNN, mean pool | 43 | 64 | 72 | 69 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.508 [0.460, 0.560] | 0.444 [0.385, 0.511] | 0.584 [0.504, 0.664] | 0.561 [0.505, 0.624] | 0.496 [0.442, 0.552] |
| CNN, mean pool | 0.524 [0.480, 0.569] | 0.341 [0.281, 0.400] | 0.743 [0.673, 0.814] | 0.613 [0.541, 0.696] | 0.438 [0.378, 0.500] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60 | 75 | 47 | 66 |
| CNN, mean pool | 46 | 89 | 29 | 84 |
