# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.601 [0.572, 0.633] | 0.626 [0.570, 0.682] | 0.582 [0.546, 0.617] | 0.532 [0.504, 0.562] | 0.575 [0.538, 0.611] |
| CNN, mean pool | 0.456 [0.423, 0.488] | 0.626 [0.561, 0.692] | 0.326 [0.291, 0.362] | 0.414 [0.386, 0.440] | 0.498 [0.458, 0.536] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67 | 40 | 59 | 82 |
| CNN, mean pool | 67 | 40 | 95 | 46 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.468 [0.423, 0.512] | 0.467 [0.407, 0.533] | 0.469 [0.407, 0.531] | 0.512 [0.468, 0.556] | 0.488 [0.437, 0.539] |
| CNN, mean pool | 0.468 [0.419, 0.516] | 0.467 [0.400, 0.533] | 0.469 [0.407, 0.531] | 0.512 [0.464, 0.560] | 0.488 [0.433, 0.540] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 63 | 72 | 60 | 53 |
| CNN, mean pool | 63 | 72 | 60 | 53 |
