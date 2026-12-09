# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.672 [0.653, 0.688] | 0.622 [0.600, 0.644] | 0.762 [0.734, 0.789] | 0.822 [0.804, 0.840] | 0.708 [0.689, 0.725] |
| CNN, mean pool | 0.659 [0.641, 0.676] | 0.595 [0.571, 0.617] | 0.773 [0.745, 0.801] | 0.822 [0.803, 0.841] | 0.690 [0.672, 0.708] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 396 | 241 | 86 | 275 |
| CNN, mean pool | 379 | 258 | 82 | 279 |
