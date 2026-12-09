# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.573 [0.536, 0.613] | 0.645 [0.579, 0.710] | 0.518 [0.475, 0.560] | 0.504 [0.469, 0.538] | 0.566 [0.521, 0.609] |
| CNN, mean pool | 0.589 [0.556, 0.621] | 0.617 [0.570, 0.664] | 0.567 [0.525, 0.610] | 0.520 [0.488, 0.552] | 0.564 [0.527, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69 | 38 | 68 | 73 |
| CNN, mean pool | 66 | 41 | 61 | 80 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.544 [0.488, 0.601] | 0.489 [0.415, 0.563] | 0.611 [0.531, 0.699] | 0.600 [0.536, 0.667] | 0.539 [0.476, 0.600] |
| CNN, mean pool | 0.528 [0.476, 0.581] | 0.400 [0.326, 0.467] | 0.681 [0.611, 0.752] | 0.600 [0.529, 0.674] | 0.480 [0.409, 0.545] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 66 | 69 | 44 | 69 |
| CNN, mean pool | 54 | 81 | 36 | 77 |
