# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.585 [0.573, 0.597] | 0.710 [0.692, 0.720] | 0.489 [0.482, 0.504] | 0.514 [0.503, 0.524] | 0.596 [0.583, 0.606] |
| CNN + ECA, mean pool | 0.593 [0.577, 0.613] | 0.523 [0.486, 0.570] | 0.645 [0.645, 0.645] | 0.528 [0.510, 0.550] | 0.526 [0.498, 0.560] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 76 | 31 | 72 | 69 |
| CNN + ECA, mean pool | 56 | 51 | 50 | 91 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.540 [0.488, 0.589] | 0.696 [0.630, 0.763] | 0.354 [0.283, 0.434] | 0.563 [0.525, 0.600] | 0.623 [0.575, 0.664] |
| CNN + ECA, mean pool | 0.468 [0.419, 0.520] | 0.237 [0.170, 0.304] | 0.743 [0.673, 0.814] | 0.525 [0.422, 0.625] | 0.327 [0.246, 0.406] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 94 | 41 | 73 | 40 |
| CNN + ECA, mean pool | 32 | 103 | 29 | 84 |
