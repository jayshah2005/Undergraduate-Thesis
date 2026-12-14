# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.585 [0.573, 0.597] | 0.710 [0.692, 0.720] | 0.489 [0.482, 0.504] | 0.514 [0.503, 0.524] | 0.596 [0.583, 0.606] |
| CNN + CBAM, mean pool | 0.577 [0.552, 0.601] | 0.664 [0.617, 0.701] | 0.511 [0.489, 0.539] | 0.507 [0.486, 0.529] | 0.575 [0.546, 0.600] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 76 | 31 | 72 | 69 |
| CNN + CBAM, mean pool | 71 | 36 | 69 | 72 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.544 [0.500, 0.593] | 0.637 [0.578, 0.704] | 0.434 [0.363, 0.504] | 0.573 [0.538, 0.614] | 0.604 [0.561, 0.648] |
| CNN + CBAM, mean pool | 0.520 [0.468, 0.573] | 0.526 [0.459, 0.593] | 0.513 [0.434, 0.584] | 0.563 [0.512, 0.615] | 0.544 [0.488, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 86 | 49 | 64 | 49 |
| CNN + CBAM, mean pool | 71 | 64 | 55 | 58 |
