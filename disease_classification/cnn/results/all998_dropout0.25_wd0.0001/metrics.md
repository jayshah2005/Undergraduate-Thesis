# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.640 ± 0.029 | 0.830 ± 0.048 | 0.575 ± 0.029 | 0.403 ± 0.026 | 0.542 ± 0.032 |
| CNN, mean pool | 0.658 ± 0.017 | 0.808 ± 0.059 | 0.607 ± 0.026 | 0.415 ± 0.016 | 0.548 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 212.6 | 43.4 | 315.6 | 426.4 |
| CNN, mean pool | 206.8 | 49.2 | 291.8 | 450.2 |
