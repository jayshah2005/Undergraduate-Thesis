# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.652 ± 0.015 | 0.802 ± 0.060 | 0.601 ± 0.025 | 0.409 ± 0.015 | 0.541 ± 0.024 |
| CNN, mean pool | 0.617 ± 0.025 | 0.828 ± 0.036 | 0.544 ± 0.040 | 0.386 ± 0.016 | 0.526 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 205.2 | 50.8 | 296.4 | 445.6 |
| CNN, mean pool | 212.0 | 44.0 | 338.2 | 403.8 |
