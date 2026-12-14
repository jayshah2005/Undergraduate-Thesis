# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.645 [0.628, 0.661] | 0.805 [0.773, 0.836] | 0.590 [0.571, 0.609] | 0.404 [0.389, 0.418] | 0.538 [0.519, 0.556] |
| CNN + CBAM, mean pool | 0.667 [0.653, 0.681] | 0.836 [0.805, 0.863] | 0.609 [0.593, 0.624] | 0.425 [0.411, 0.438] | 0.563 [0.545, 0.580] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 206 | 50 | 304 | 438 |
| CNN + CBAM, mean pool | 214 | 42 | 290 | 452 |
