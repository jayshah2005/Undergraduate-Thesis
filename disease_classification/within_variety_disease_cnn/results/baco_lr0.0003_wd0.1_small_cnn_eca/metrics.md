# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.581 [0.556, 0.605] | 0.682 [0.636, 0.720] | 0.504 [0.475, 0.532] | 0.510 [0.489, 0.532] | 0.584 [0.556, 0.609] |
| CNN + ECA, mean pool | 0.581 [0.556, 0.601] | 0.458 [0.430, 0.486] | 0.674 [0.645, 0.709] | 0.516 [0.485, 0.545] | 0.485 [0.458, 0.510] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 73 | 34 | 70 | 71 |
| CNN + ECA, mean pool | 49 | 58 | 46 | 95 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.480 [0.423, 0.536] | 0.385 [0.311, 0.459] | 0.593 [0.504, 0.681] | 0.531 [0.459, 0.602] | 0.446 [0.377, 0.511] |
| CNN + ECA, mean pool | 0.480 [0.427, 0.532] | 0.319 [0.252, 0.385] | 0.673 [0.593, 0.752] | 0.537 [0.457, 0.618] | 0.400 [0.324, 0.473] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 52 | 83 | 46 | 67 |
| CNN + ECA, mean pool | 43 | 92 | 37 | 76 |
