# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.544 [0.500, 0.584] | 0.475 [0.418, 0.533] | 0.609 [0.547, 0.664] | 0.537 [0.487, 0.587] | 0.504 [0.453, 0.553] |
| CNN, mean pool | 0.564 [0.524, 0.604] | 0.492 [0.434, 0.541] | 0.633 [0.570, 0.688] | 0.561 [0.514, 0.607] | 0.524 [0.478, 0.568] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58 | 64 | 50 | 78 |
| CNN, mean pool | 60 | 62 | 47 | 81 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.652 [0.604, 0.700] | 0.432 [0.352, 0.523] | 0.772 [0.716, 0.827] | 0.507 [0.427, 0.591] | 0.466 [0.389, 0.542] |
| CNN, mean pool | 0.636 [0.580, 0.688] | 0.455 [0.364, 0.545] | 0.735 [0.667, 0.796] | 0.482 [0.402, 0.560] | 0.468 [0.384, 0.546] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38 | 50 | 37 | 125 |
| CNN, mean pool | 40 | 48 | 43 | 119 |
