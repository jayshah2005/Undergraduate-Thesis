# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.594 ± 0.039 | 0.844 ± 0.019 | 0.508 ± 0.052 | 0.373 ± 0.025 | 0.517 ± 0.025 |
| CNN, mean pool | 0.596 ± 0.011 | 0.830 ± 0.048 | 0.515 ± 0.024 | 0.371 ± 0.008 | 0.513 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 216.0 | 40.0 | 364.8 | 377.2 |
| CNN, mean pool | 212.4 | 43.6 | 360.0 | 382.0 |
