# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.601 [0.569, 0.633] | 0.636 [0.579, 0.692] | 0.574 [0.539, 0.617] | 0.531 [0.500, 0.565] | 0.579 [0.539, 0.617] |
| CNN + CBAM, mean pool | 0.585 [0.548, 0.621] | 0.636 [0.579, 0.692] | 0.546 [0.504, 0.596] | 0.515 [0.481, 0.550] | 0.569 [0.529, 0.609] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 68 | 39 | 60 | 81 |
| CNN + CBAM, mean pool | 68 | 39 | 64 | 77 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.504 [0.452, 0.560] | 0.474 [0.400, 0.548] | 0.540 [0.469, 0.611] | 0.552 [0.496, 0.607] | 0.510 [0.446, 0.573] |
| CNN + CBAM, mean pool | 0.504 [0.448, 0.560] | 0.393 [0.319, 0.467] | 0.637 [0.558, 0.717] | 0.564 [0.489, 0.637] | 0.463 [0.393, 0.530] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 64 | 71 | 52 | 61 |
| CNN + CBAM, mean pool | 53 | 82 | 41 | 72 |
