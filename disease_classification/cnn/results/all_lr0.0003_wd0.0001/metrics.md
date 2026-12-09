# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.657 [0.640, 0.673] | 0.595 [0.573, 0.617] | 0.767 [0.740, 0.795] | 0.819 [0.801, 0.836] | 0.689 [0.671, 0.706] |
| CNN, mean pool | 0.676 [0.659, 0.692] | 0.636 [0.614, 0.656] | 0.748 [0.720, 0.776] | 0.817 [0.800, 0.834] | 0.715 [0.698, 0.730] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 379 | 258 | 84 | 277 |
| CNN, mean pool | 405 | 232 | 91 | 270 |
