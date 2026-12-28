# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.587 ± 0.013 | 0.820 ± 0.040 | 0.506 ± 0.028 | 0.364 ± 0.007 | 0.504 ± 0.010 |
| CNN, mean pool | 0.580 ± 0.020 | 0.841 ± 0.023 | 0.490 ± 0.026 | 0.363 ± 0.013 | 0.507 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 209.8 | 46.2 | 366.4 | 375.6 |
| CNN, mean pool | 215.4 | 40.6 | 378.2 | 363.8 |
