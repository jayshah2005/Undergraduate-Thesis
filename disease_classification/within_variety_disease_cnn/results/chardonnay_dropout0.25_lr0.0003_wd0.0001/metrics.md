# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.540 [0.512, 0.572] | 0.631 [0.598, 0.672] | 0.453 [0.406, 0.500] | 0.524 [0.500, 0.551] | 0.572 [0.545, 0.600] |
| CNN, mean pool | 0.556 [0.536, 0.576] | 0.648 [0.648, 0.648] | 0.469 [0.430, 0.508] | 0.537 [0.520, 0.556] | 0.587 [0.577, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 77 | 45 | 70 | 58 |
| CNN, mean pool | 79 | 43 | 68 | 60 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.604 [0.552, 0.656] | 0.432 [0.341, 0.523] | 0.698 [0.636, 0.759] | 0.437 [0.363, 0.512] | 0.434 [0.355, 0.508] |
| CNN, mean pool | 0.640 [0.592, 0.688] | 0.386 [0.295, 0.477] | 0.778 [0.716, 0.833] | 0.486 [0.394, 0.574] | 0.430 [0.340, 0.509] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 38 | 50 | 49 | 113 |
| CNN, mean pool | 34 | 54 | 36 | 126 |
