# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.648 [0.629, 0.667] | 0.575 [0.551, 0.598] | 0.778 [0.748, 0.809] | 0.821 [0.800, 0.841] | 0.676 [0.656, 0.695] |
| CNN + CBAM, mean pool | 0.663 [0.642, 0.683] | 0.630 [0.603, 0.655] | 0.723 [0.693, 0.754] | 0.800 [0.782, 0.820] | 0.705 [0.683, 0.724] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 366 | 271 | 80 | 281 |
| CNN + CBAM, mean pool | 401 | 236 | 100 | 261 |
