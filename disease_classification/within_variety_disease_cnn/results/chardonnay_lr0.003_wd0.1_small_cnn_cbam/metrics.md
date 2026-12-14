# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.536 [0.500, 0.572] | 0.557 [0.508, 0.598] | 0.516 [0.461, 0.570] | 0.523 [0.489, 0.559] | 0.540 [0.502, 0.574] |
| CNN + CBAM, mean pool | 0.552 [0.528, 0.580] | 0.607 [0.574, 0.639] | 0.500 [0.461, 0.547] | 0.536 [0.514, 0.562] | 0.569 [0.545, 0.592] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 68 | 54 | 62 | 66 |
| CNN + CBAM, mean pool | 74 | 48 | 64 | 64 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.656 [0.608, 0.704] | 0.409 [0.318, 0.500] | 0.790 [0.735, 0.846] | 0.514 [0.429, 0.603] | 0.456 [0.369, 0.533] |
| CNN + CBAM, mean pool | 0.608 [0.556, 0.656] | 0.477 [0.398, 0.568] | 0.679 [0.617, 0.741] | 0.447 [0.381, 0.512] | 0.462 [0.391, 0.530] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 36 | 52 | 34 | 128 |
| CNN + CBAM, mean pool | 42 | 46 | 52 | 110 |
