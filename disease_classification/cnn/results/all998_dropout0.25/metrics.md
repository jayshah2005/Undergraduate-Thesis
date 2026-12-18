# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.643 ± 0.024 | 0.824 ± 0.049 | 0.581 ± 0.043 | 0.405 ± 0.018 | 0.542 ± 0.017 |
| CNN, mean pool | 0.657 ± 0.022 | 0.792 ± 0.058 | 0.610 ± 0.022 | 0.412 ± 0.022 | 0.542 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 211.0 | 45.0 | 311.2 | 430.8 |
| CNN, mean pool | 202.8 | 53.2 | 289.2 | 452.8 |
