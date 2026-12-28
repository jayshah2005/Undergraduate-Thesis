# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.620 ± 0.022 | 0.859 ± 0.052 | 0.537 ± 0.043 | 0.391 ± 0.012 | 0.537 ± 0.013 |
| CNN + ECA, mean pool | 0.627 ± 0.012 | 0.848 ± 0.030 | 0.551 ± 0.018 | 0.394 ± 0.009 | 0.538 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 219.8 | 36.2 | 343.4 | 398.6 |
| CNN + ECA, mean pool | 217.0 | 39.0 | 333.2 | 408.8 |
