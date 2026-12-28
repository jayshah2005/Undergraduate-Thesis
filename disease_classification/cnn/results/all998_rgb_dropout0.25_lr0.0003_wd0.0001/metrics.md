# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.615 ± 0.016 | 0.869 ± 0.020 | 0.527 ± 0.023 | 0.388 ± 0.011 | 0.536 ± 0.011 |
| CNN, mean pool | 0.621 ± 0.026 | 0.848 ± 0.032 | 0.543 ± 0.042 | 0.391 ± 0.017 | 0.535 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 222.4 | 33.6 | 351.0 | 391.0 |
| CNN, mean pool | 217.0 | 39.0 | 338.8 | 403.2 |
