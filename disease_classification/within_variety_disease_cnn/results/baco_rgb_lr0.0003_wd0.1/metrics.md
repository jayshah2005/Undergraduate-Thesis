# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.419 [0.383, 0.456] | 0.355 [0.290, 0.421] | 0.468 [0.426, 0.518] | 0.336 [0.291, 0.379] | 0.345 [0.294, 0.396] |
| CNN, mean pool | 0.440 [0.403, 0.476] | 0.290 [0.234, 0.346] | 0.553 [0.504, 0.603] | 0.330 [0.280, 0.381] | 0.308 [0.255, 0.360] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38 | 69 | 75 | 66 |
| CNN, mean pool | 31 | 76 | 63 | 78 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.512 [0.464, 0.565] | 0.370 [0.304, 0.437] | 0.681 [0.611, 0.752] | 0.581 [0.512, 0.656] | 0.452 [0.389, 0.516] |
| CNN, mean pool | 0.500 [0.456, 0.548] | 0.407 [0.348, 0.467] | 0.611 [0.540, 0.681] | 0.556 [0.500, 0.616] | 0.470 [0.416, 0.527] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50 | 85 | 36 | 77 |
| CNN, mean pool | 55 | 80 | 44 | 69 |
