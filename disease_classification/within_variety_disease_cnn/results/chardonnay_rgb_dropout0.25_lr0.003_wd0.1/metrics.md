# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.548 [0.512, 0.584] | 0.566 [0.516, 0.607] | 0.531 [0.484, 0.586] | 0.535 [0.500, 0.570] | 0.550 [0.512, 0.583] |
| CNN, mean pool | 0.556 [0.520, 0.596] | 0.549 [0.492, 0.598] | 0.562 [0.508, 0.617] | 0.545 [0.508, 0.586] | 0.547 [0.504, 0.585] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69 | 53 | 60 | 68 |
| CNN, mean pool | 67 | 55 | 56 | 72 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.628 [0.580, 0.672] | 0.557 [0.477, 0.636] | 0.667 [0.611, 0.722] | 0.476 [0.421, 0.532] | 0.513 [0.454, 0.569] |
| CNN, mean pool | 0.660 [0.608, 0.708] | 0.545 [0.466, 0.625] | 0.722 [0.660, 0.784] | 0.516 [0.448, 0.588] | 0.530 [0.463, 0.593] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 49 | 39 | 54 | 108 |
| CNN, mean pool | 48 | 40 | 45 | 117 |
