# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.560 [0.536, 0.585] | 0.514 [0.477, 0.561] | 0.596 [0.560, 0.624] | 0.491 [0.464, 0.519] | 0.502 [0.474, 0.535] |
| CNN, mean pool | 0.548 [0.516, 0.585] | 0.570 [0.523, 0.626] | 0.532 [0.482, 0.575] | 0.480 [0.449, 0.515] | 0.521 [0.487, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55 | 52 | 57 | 84 |
| CNN, mean pool | 61 | 46 | 66 | 75 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.488 [0.440, 0.536] | 0.511 [0.444, 0.578] | 0.460 [0.398, 0.531] | 0.531 [0.485, 0.575] | 0.521 [0.467, 0.575] |
| CNN, mean pool | 0.508 [0.476, 0.544] | 0.600 [0.548, 0.644] | 0.398 [0.354, 0.451] | 0.544 [0.516, 0.572] | 0.570 [0.534, 0.605] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69 | 66 | 61 | 52 |
| CNN, mean pool | 81 | 54 | 68 | 45 |
