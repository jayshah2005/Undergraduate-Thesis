# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.584 ± 0.018 | 0.841 ± 0.025 | 0.496 ± 0.032 | 0.365 ± 0.009 | 0.509 ± 0.006 |
| CNN, mean pool | 0.596 ± 0.016 | 0.855 ± 0.012 | 0.507 ± 0.023 | 0.375 ± 0.010 | 0.521 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 215.2 | 40.8 | 374.2 | 367.8 |
| CNN, mean pool | 219.0 | 37.0 | 366.0 | 376.0 |
