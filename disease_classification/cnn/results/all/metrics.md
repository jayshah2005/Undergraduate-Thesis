# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.653 [0.636, 0.669] | 0.590 [0.567, 0.611] | 0.765 [0.737, 0.789] | 0.816 [0.798, 0.833] | 0.685 [0.667, 0.701] |
| CNN, mean pool | 0.678 [0.660, 0.694] | 0.641 [0.619, 0.661] | 0.745 [0.717, 0.776] | 0.816 [0.798, 0.834] | 0.718 [0.700, 0.733] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 376 | 261 | 85 | 276 |
| CNN, mean pool | 408 | 229 | 92 | 269 |
