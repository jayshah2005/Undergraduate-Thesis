# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.666 [0.649, 0.684] | 0.609 [0.587, 0.631] | 0.767 [0.740, 0.798] | 0.822 [0.803, 0.842] | 0.700 [0.682, 0.717] |
| CNN, mean pool | 0.675 [0.659, 0.691] | 0.630 [0.609, 0.650] | 0.756 [0.731, 0.781] | 0.820 [0.804, 0.836] | 0.712 [0.696, 0.728] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 388 | 249 | 84 | 277 |
| CNN, mean pool | 401 | 236 | 88 | 273 |
