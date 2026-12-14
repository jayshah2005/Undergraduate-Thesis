# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.569 [0.544, 0.593] | 0.645 [0.598, 0.692] | 0.511 [0.489, 0.539] | 0.500 [0.477, 0.522] | 0.563 [0.531, 0.593] |
| CNN, mean pool | 0.540 [0.504, 0.581] | 0.411 [0.346, 0.477] | 0.638 [0.596, 0.681] | 0.463 [0.414, 0.515] | 0.436 [0.379, 0.493] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69 | 38 | 69 | 72 |
| CNN, mean pool | 44 | 63 | 51 | 90 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.484 [0.444, 0.528] | 0.304 [0.244, 0.363] | 0.699 [0.637, 0.761] | 0.547 [0.479, 0.618] | 0.390 [0.330, 0.451] |
| CNN, mean pool | 0.508 [0.464, 0.552] | 0.341 [0.281, 0.400] | 0.708 [0.637, 0.779] | 0.582 [0.514, 0.655] | 0.430 [0.369, 0.491] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41 | 94 | 34 | 79 |
| CNN, mean pool | 46 | 89 | 33 | 80 |
