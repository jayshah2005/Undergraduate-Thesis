# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.556 [0.520, 0.593] | 0.645 [0.589, 0.701] | 0.489 [0.440, 0.539] | 0.489 [0.459, 0.521] | 0.556 [0.521, 0.593] |
| CNN + ECA, mean pool | 0.581 [0.552, 0.609] | 0.598 [0.551, 0.645] | 0.567 [0.532, 0.603] | 0.512 [0.484, 0.538] | 0.552 [0.519, 0.582] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69 | 38 | 72 | 69 |
| CNN + ECA, mean pool | 64 | 43 | 61 | 80 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.528 [0.476, 0.577] | 0.511 [0.444, 0.585] | 0.549 [0.478, 0.619] | 0.575 [0.523, 0.628] | 0.541 [0.484, 0.598] |
| CNN + ECA, mean pool | 0.516 [0.468, 0.565] | 0.430 [0.363, 0.496] | 0.619 [0.548, 0.690] | 0.574 [0.515, 0.635] | 0.492 [0.429, 0.552] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69 | 66 | 51 | 62 |
| CNN + ECA, mean pool | 58 | 77 | 43 | 70 |
