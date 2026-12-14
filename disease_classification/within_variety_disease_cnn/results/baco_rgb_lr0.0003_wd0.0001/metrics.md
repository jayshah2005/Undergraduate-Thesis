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
| CNN, attention pool | 0.496 [0.452, 0.544] | 0.333 [0.274, 0.393] | 0.690 [0.619, 0.761] | 0.562 [0.494, 0.639] | 0.419 [0.356, 0.479] |
| CNN, mean pool | 0.508 [0.464, 0.556] | 0.422 [0.363, 0.482] | 0.611 [0.540, 0.681] | 0.564 [0.510, 0.624] | 0.483 [0.429, 0.539] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 45 | 90 | 35 | 78 |
| CNN, mean pool | 57 | 78 | 44 | 69 |
