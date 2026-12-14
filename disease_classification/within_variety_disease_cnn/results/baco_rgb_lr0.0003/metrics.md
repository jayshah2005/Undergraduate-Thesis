# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.423 [0.387, 0.464] | 0.355 [0.290, 0.421] | 0.475 [0.426, 0.525] | 0.339 [0.294, 0.383] | 0.347 [0.295, 0.397] |
| CNN, mean pool | 0.440 [0.403, 0.476] | 0.290 [0.234, 0.346] | 0.553 [0.504, 0.603] | 0.330 [0.280, 0.381] | 0.308 [0.255, 0.360] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38 | 69 | 74 | 67 |
| CNN, mean pool | 31 | 76 | 63 | 78 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.500 [0.456, 0.548] | 0.333 [0.274, 0.393] | 0.699 [0.628, 0.770] | 0.570 [0.500, 0.646] | 0.421 [0.358, 0.481] |
| CNN, mean pool | 0.508 [0.468, 0.552] | 0.444 [0.393, 0.504] | 0.584 [0.522, 0.655] | 0.561 [0.514, 0.612] | 0.496 [0.448, 0.545] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 45 | 90 | 34 | 79 |
| CNN, mean pool | 60 | 75 | 47 | 66 |
