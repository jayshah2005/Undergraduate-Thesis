# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.669 [0.653, 0.685] | 0.617 [0.597, 0.637] | 0.762 [0.734, 0.789] | 0.820 [0.803, 0.838] | 0.704 [0.687, 0.720] |
| CNN, mean pool | 0.671 [0.652, 0.689] | 0.612 [0.589, 0.634] | 0.776 [0.745, 0.803] | 0.828 [0.809, 0.847] | 0.704 [0.684, 0.722] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 393 | 244 | 86 | 275 |
| CNN, mean pool | 390 | 247 | 81 | 280 |
