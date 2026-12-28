# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.581 ± 0.028 | 0.859 ± 0.052 | 0.485 ± 0.029 | 0.365 ± 0.022 | 0.512 ± 0.029 |
| CNN + ECA, mean pool | 0.583 ± 0.026 | 0.845 ± 0.043 | 0.493 ± 0.040 | 0.366 ± 0.016 | 0.510 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 219.8 | 36.2 | 382.4 | 359.6 |
| CNN + ECA, mean pool | 216.4 | 39.6 | 376.2 | 365.8 |
