# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.585 [0.569, 0.601] | 0.710 [0.692, 0.720] | 0.489 [0.468, 0.511] | 0.514 [0.500, 0.527] | 0.596 [0.582, 0.609] |
| CNN + CBAM, mean pool | 0.560 [0.540, 0.577] | 0.673 [0.636, 0.710] | 0.475 [0.461, 0.482] | 0.493 [0.476, 0.507] | 0.569 [0.544, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 76 | 31 | 72 | 69 |
| CNN + CBAM, mean pool | 72 | 35 | 74 | 67 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.504 [0.468, 0.544] | 0.496 [0.444, 0.548] | 0.513 [0.460, 0.575] | 0.549 [0.512, 0.590] | 0.521 [0.480, 0.563] |
| CNN + CBAM, mean pool | 0.496 [0.448, 0.544] | 0.474 [0.407, 0.541] | 0.522 [0.451, 0.593] | 0.542 [0.492, 0.595] | 0.506 [0.448, 0.564] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 67 | 68 | 55 | 58 |
| CNN + CBAM, mean pool | 64 | 71 | 54 | 59 |
