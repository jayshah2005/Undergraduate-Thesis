# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.548 [0.516, 0.576] | 0.623 [0.598, 0.648] | 0.477 [0.422, 0.531] | 0.531 [0.503, 0.560] | 0.574 [0.551, 0.595] |
| CNN, mean pool | 0.564 [0.536, 0.596] | 0.557 [0.525, 0.590] | 0.570 [0.523, 0.617] | 0.553 [0.523, 0.585] | 0.555 [0.526, 0.584] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 76 | 46 | 67 | 61 |
| CNN, mean pool | 68 | 54 | 55 | 73 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.548 [0.500, 0.592] | 0.466 [0.375, 0.545] | 0.593 [0.537, 0.648] | 0.383 [0.327, 0.434] | 0.421 [0.352, 0.480] |
| CNN, mean pool | 0.636 [0.588, 0.680] | 0.341 [0.250, 0.420] | 0.796 [0.741, 0.846] | 0.476 [0.383, 0.567] | 0.397 [0.312, 0.476] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41 | 47 | 66 | 96 |
| CNN, mean pool | 30 | 58 | 33 | 129 |
