# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.613 ± 0.015 | 0.873 ± 0.024 | 0.524 ± 0.027 | 0.388 ± 0.009 | 0.537 ± 0.008 |
| CNN, mean pool | 0.628 ± 0.018 | 0.849 ± 0.048 | 0.552 ± 0.040 | 0.396 ± 0.009 | 0.540 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 223.4 | 32.6 | 353.2 | 388.8 |
| CNN, mean pool | 217.4 | 38.6 | 332.2 | 409.8 |
