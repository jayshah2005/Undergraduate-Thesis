# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.655 [0.637, 0.672] | 0.597 [0.573, 0.619] | 0.759 [0.731, 0.787] | 0.814 [0.795, 0.832] | 0.688 [0.669, 0.706] |
| CNN, mean pool | 0.672 [0.654, 0.689] | 0.626 [0.604, 0.647] | 0.753 [0.726, 0.781] | 0.818 [0.800, 0.836] | 0.709 [0.692, 0.726] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 380 | 257 | 87 | 274 |
| CNN, mean pool | 399 | 238 | 89 | 272 |
