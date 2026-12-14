# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.540 [0.516, 0.565] | 0.402 [0.355, 0.449] | 0.645 [0.617, 0.674] | 0.462 [0.427, 0.495] | 0.430 [0.388, 0.470] |
| CNN, mean pool | 0.544 [0.516, 0.569] | 0.720 [0.692, 0.748] | 0.411 [0.369, 0.454] | 0.481 [0.462, 0.500] | 0.577 [0.558, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 64 | 50 | 91 |
| CNN, mean pool | 77 | 30 | 83 | 58 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 [0.452, 0.540] | 0.319 [0.267, 0.370] | 0.708 [0.637, 0.779] | 0.566 [0.494, 0.642] | 0.408 [0.351, 0.463] |
| CNN, mean pool | 0.484 [0.435, 0.536] | 0.452 [0.385, 0.519] | 0.522 [0.451, 0.602] | 0.530 [0.478, 0.586] | 0.488 [0.432, 0.546] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 92 | 33 | 80 |
| CNN, mean pool | 61 | 74 | 54 | 59 |
