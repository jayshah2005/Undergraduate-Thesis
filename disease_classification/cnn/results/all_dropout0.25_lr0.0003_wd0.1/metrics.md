# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.677 [0.661, 0.693] | 0.626 [0.606, 0.645] | 0.767 [0.742, 0.795] | 0.826 [0.810, 0.844] | 0.713 [0.696, 0.728] |
| CNN, mean pool | 0.673 [0.656, 0.690] | 0.619 [0.595, 0.642] | 0.770 [0.742, 0.798] | 0.826 [0.808, 0.844] | 0.707 [0.688, 0.725] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 399 | 238 | 84 | 277 |
| CNN, mean pool | 394 | 243 | 83 | 278 |
