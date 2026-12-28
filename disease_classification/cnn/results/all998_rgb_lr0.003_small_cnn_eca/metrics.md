# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.591 ± 0.024 | 0.857 ± 0.036 | 0.499 ± 0.043 | 0.372 ± 0.012 | 0.518 ± 0.008 |
| CNN + ECA, mean pool | 0.584 ± 0.007 | 0.850 ± 0.018 | 0.493 ± 0.012 | 0.366 ± 0.004 | 0.512 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 219.4 | 36.6 | 371.8 | 370.2 |
| CNN + ECA, mean pool | 217.6 | 38.4 | 376.4 | 365.6 |
