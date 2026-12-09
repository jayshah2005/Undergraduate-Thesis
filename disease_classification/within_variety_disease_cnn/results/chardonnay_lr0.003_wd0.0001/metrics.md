# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.568 [0.540, 0.596] | 0.590 [0.549, 0.623] | 0.547 [0.500, 0.594] | 0.554 [0.526, 0.582] | 0.571 [0.543, 0.596] |
| CNN, mean pool | 0.540 [0.512, 0.568] | 0.598 [0.566, 0.631] | 0.484 [0.438, 0.531] | 0.525 [0.500, 0.552] | 0.559 [0.533, 0.584] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 72 | 50 | 58 | 70 |
| CNN, mean pool | 73 | 49 | 66 | 62 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.604 [0.556, 0.652] | 0.523 [0.443, 0.602] | 0.648 [0.593, 0.710] | 0.447 [0.389, 0.505] | 0.482 [0.417, 0.543] |
| CNN, mean pool | 0.652 [0.604, 0.700] | 0.432 [0.341, 0.523] | 0.772 [0.716, 0.827] | 0.507 [0.426, 0.588] | 0.466 [0.379, 0.543] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 46 | 42 | 57 | 105 |
| CNN, mean pool | 38 | 50 | 37 | 125 |
