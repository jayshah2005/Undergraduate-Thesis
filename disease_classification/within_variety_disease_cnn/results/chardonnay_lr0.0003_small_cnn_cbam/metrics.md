# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.548 [0.516, 0.576] | 0.459 [0.418, 0.500] | 0.633 [0.586, 0.680] | 0.544 [0.505, 0.580] | 0.498 [0.462, 0.529] |
| CNN + CBAM, mean pool | 0.568 [0.540, 0.596] | 0.533 [0.492, 0.574] | 0.602 [0.562, 0.641] | 0.560 [0.530, 0.591] | 0.546 [0.513, 0.579] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 56 | 66 | 47 | 81 |
| CNN + CBAM, mean pool | 65 | 57 | 51 | 77 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.580 [0.528, 0.628] | 0.511 [0.432, 0.591] | 0.617 [0.556, 0.679] | 0.421 [0.364, 0.476] | 0.462 [0.396, 0.519] |
| CNN + CBAM, mean pool | 0.636 [0.584, 0.684] | 0.500 [0.409, 0.591] | 0.710 [0.648, 0.772] | 0.484 [0.412, 0.554] | 0.492 [0.417, 0.559] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 45 | 43 | 62 | 100 |
| CNN + CBAM, mean pool | 44 | 44 | 47 | 115 |
