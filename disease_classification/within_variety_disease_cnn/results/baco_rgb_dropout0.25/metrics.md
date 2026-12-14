# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.488 [0.452, 0.524] | 0.355 [0.308, 0.411] | 0.589 [0.539, 0.638] | 0.396 [0.351, 0.442] | 0.374 [0.327, 0.424] |
| CNN, mean pool | 0.464 [0.427, 0.500] | 0.262 [0.215, 0.308] | 0.617 [0.567, 0.674] | 0.341 [0.293, 0.395] | 0.296 [0.253, 0.344] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38 | 69 | 58 | 83 |
| CNN, mean pool | 28 | 79 | 54 | 87 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 [0.456, 0.540] | 0.356 [0.304, 0.415] | 0.664 [0.602, 0.735] | 0.558 [0.500, 0.625] | 0.434 [0.380, 0.491] |
| CNN, mean pool | 0.520 [0.476, 0.569] | 0.311 [0.259, 0.370] | 0.770 [0.708, 0.832] | 0.618 [0.537, 0.703] | 0.414 [0.351, 0.477] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 48 | 87 | 38 | 75 |
| CNN, mean pool | 42 | 93 | 26 | 87 |
