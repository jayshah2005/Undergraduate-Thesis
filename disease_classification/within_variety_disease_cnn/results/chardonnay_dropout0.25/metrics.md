# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.568 [0.540, 0.596] | 0.574 [0.533, 0.607] | 0.562 [0.516, 0.609] | 0.556 [0.527, 0.585] | 0.565 [0.536, 0.593] |
| CNN, mean pool | 0.576 [0.544, 0.608] | 0.557 [0.516, 0.598] | 0.594 [0.539, 0.641] | 0.567 [0.532, 0.600] | 0.562 [0.527, 0.594] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 70 | 52 | 56 | 72 |
| CNN, mean pool | 68 | 54 | 52 | 76 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.596 [0.540, 0.648] | 0.455 [0.375, 0.545] | 0.673 [0.605, 0.735] | 0.430 [0.361, 0.500] | 0.442 [0.369, 0.508] |
| CNN, mean pool | 0.620 [0.572, 0.668] | 0.409 [0.318, 0.500] | 0.735 [0.679, 0.796] | 0.456 [0.382, 0.536] | 0.431 [0.353, 0.506] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40 | 48 | 53 | 109 |
| CNN, mean pool | 36 | 52 | 43 | 119 |
