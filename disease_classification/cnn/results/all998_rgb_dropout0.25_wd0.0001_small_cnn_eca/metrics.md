# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.592 ± 0.016 | 0.850 ± 0.030 | 0.503 ± 0.029 | 0.371 ± 0.009 | 0.517 ± 0.009 |
| CNN + ECA, mean pool | 0.616 ± 0.012 | 0.840 ± 0.025 | 0.539 ± 0.024 | 0.386 ± 0.006 | 0.529 ± 0.004 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 217.6 | 38.4 | 368.8 | 373.2 |
| CNN + ECA, mean pool | 215.0 | 41.0 | 342.0 | 400.0 |
