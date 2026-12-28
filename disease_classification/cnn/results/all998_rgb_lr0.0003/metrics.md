# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.611 ± 0.016 | 0.891 ± 0.009 | 0.515 ± 0.023 | 0.388 ± 0.010 | 0.540 ± 0.009 |
| CNN, mean pool | 0.628 ± 0.016 | 0.841 ± 0.042 | 0.554 ± 0.035 | 0.395 ± 0.008 | 0.537 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 228.0 | 28.0 | 360.0 | 382.0 |
| CNN, mean pool | 215.4 | 40.6 | 330.8 | 411.2 |
