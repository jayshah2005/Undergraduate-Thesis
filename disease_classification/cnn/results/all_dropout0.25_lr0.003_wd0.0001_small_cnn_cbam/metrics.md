# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | 0.658 [0.641, 0.674] | 0.611 [0.589, 0.631] | 0.742 [0.717, 0.767] | 0.807 [0.790, 0.824] | 0.695 [0.678, 0.711] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, mean pool | 389 | 248 | 93 | 268 |
