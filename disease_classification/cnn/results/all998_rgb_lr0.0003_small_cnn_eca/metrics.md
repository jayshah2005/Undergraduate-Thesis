# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.618 ± 0.028 | 0.859 ± 0.044 | 0.535 ± 0.051 | 0.390 ± 0.015 | 0.536 ± 0.010 |
| CNN + ECA, mean pool | 0.622 ± 0.018 | 0.865 ± 0.024 | 0.539 ± 0.031 | 0.393 ± 0.011 | 0.540 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 220.0 | 36.0 | 344.8 | 397.2 |
| CNN + ECA, mean pool | 221.4 | 34.6 | 342.2 | 399.8 |
