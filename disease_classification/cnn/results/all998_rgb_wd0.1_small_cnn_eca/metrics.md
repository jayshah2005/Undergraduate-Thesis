# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.607 ± 0.021 | 0.825 ± 0.059 | 0.531 ± 0.043 | 0.378 ± 0.012 | 0.518 ± 0.016 |
| CNN + ECA, mean pool | 0.604 ± 0.017 | 0.860 ± 0.020 | 0.515 ± 0.027 | 0.380 ± 0.010 | 0.527 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 211.2 | 44.8 | 347.8 | 394.2 |
| CNN + ECA, mean pool | 220.2 | 35.8 | 359.6 | 382.4 |
