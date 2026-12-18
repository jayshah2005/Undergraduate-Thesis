# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.661 ± 0.020 | 0.837 ± 0.048 | 0.601 ± 0.036 | 0.420 ± 0.015 | 0.559 ± 0.017 |
| CNN, mean pool | 0.644 ± 0.007 | 0.845 ± 0.045 | 0.575 ± 0.010 | 0.407 ± 0.009 | 0.549 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 214.2 | 41.8 | 296.2 | 445.8 |
| CNN, mean pool | 216.4 | 39.6 | 315.6 | 426.4 |
