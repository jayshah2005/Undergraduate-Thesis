# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.598 ± 0.013 | 0.826 ± 0.023 | 0.519 ± 0.021 | 0.372 ± 0.008 | 0.513 ± 0.008 |
| CNN, mean pool | 0.603 ± 0.031 | 0.820 ± 0.035 | 0.528 ± 0.054 | 0.376 ± 0.017 | 0.515 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 211.4 | 44.6 | 356.6 | 385.4 |
| CNN, mean pool | 210.0 | 46.0 | 350.4 | 391.6 |
