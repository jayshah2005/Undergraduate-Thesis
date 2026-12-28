# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.593 ± 0.027 | 0.828 ± 0.023 | 0.511 ± 0.041 | 0.370 ± 0.016 | 0.511 ± 0.013 |
| CNN, mean pool | 0.598 ± 0.020 | 0.834 ± 0.032 | 0.516 ± 0.036 | 0.373 ± 0.010 | 0.516 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 212.0 | 44.0 | 362.6 | 379.4 |
| CNN, mean pool | 213.6 | 42.4 | 359.2 | 382.8 |
