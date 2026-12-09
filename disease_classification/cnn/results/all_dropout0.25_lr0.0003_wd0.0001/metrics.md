# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.675 [0.658, 0.692] | 0.625 [0.604, 0.645] | 0.765 [0.737, 0.792] | 0.824 [0.807, 0.842] | 0.711 [0.694, 0.727] |
| CNN, mean pool | 0.663 [0.644, 0.679] | 0.598 [0.575, 0.619] | 0.778 [0.751, 0.806] | 0.826 [0.808, 0.844] | 0.694 [0.675, 0.711] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 398 | 239 | 85 | 276 |
| CNN, mean pool | 381 | 256 | 80 | 281 |
