# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.566 [0.541, 0.588] | 0.671 [0.624, 0.714] | 0.511 [0.485, 0.538] | 0.415 [0.393, 0.435] | 0.513 [0.484, 0.540] |
| CNN + CBAM, mean pool | 0.561 [0.540, 0.582] | 0.722 [0.675, 0.765] | 0.479 [0.456, 0.501] | 0.417 [0.399, 0.435] | 0.529 [0.501, 0.553] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 171 | 84 | 241 | 252 |
| CNN + CBAM, mean pool | 184 | 71 | 257 | 236 |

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
