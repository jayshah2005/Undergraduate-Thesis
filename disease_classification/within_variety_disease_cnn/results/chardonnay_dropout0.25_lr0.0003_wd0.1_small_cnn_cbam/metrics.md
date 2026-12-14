# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.560 [0.528, 0.592] | 0.508 [0.475, 0.541] | 0.609 [0.555, 0.656] | 0.554 [0.518, 0.590] | 0.530 [0.500, 0.560] |
| CNN + CBAM, mean pool | 0.572 [0.540, 0.604] | 0.541 [0.500, 0.582] | 0.602 [0.555, 0.648] | 0.564 [0.529, 0.598] | 0.552 [0.519, 0.583] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 62 | 60 | 50 | 78 |
| CNN + CBAM, mean pool | 66 | 56 | 51 | 77 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.524 [0.476, 0.572] | 0.557 [0.477, 0.636] | 0.506 [0.444, 0.568] | 0.380 [0.333, 0.425] | 0.452 [0.394, 0.507] |
| CNN + CBAM, mean pool | 0.552 [0.496, 0.604] | 0.511 [0.420, 0.602] | 0.574 [0.506, 0.642] | 0.395 [0.340, 0.452] | 0.446 [0.382, 0.508] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 49 | 39 | 80 | 82 |
| CNN + CBAM, mean pool | 45 | 43 | 69 | 93 |
