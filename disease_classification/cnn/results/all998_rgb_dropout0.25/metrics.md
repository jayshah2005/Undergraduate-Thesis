# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.595 ± 0.016 | 0.850 ± 0.025 | 0.507 ± 0.028 | 0.373 ± 0.008 | 0.518 ± 0.006 |
| CNN, mean pool | 0.601 ± 0.015 | 0.849 ± 0.019 | 0.515 ± 0.025 | 0.377 ± 0.008 | 0.522 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 217.6 | 38.4 | 366.0 | 376.0 |
| CNN, mean pool | 217.4 | 38.6 | 360.0 | 382.0 |
