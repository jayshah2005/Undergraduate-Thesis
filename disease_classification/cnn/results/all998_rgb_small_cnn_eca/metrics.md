# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.596 ± 0.019 | 0.832 ± 0.025 | 0.515 ± 0.026 | 0.372 ± 0.013 | 0.514 ± 0.015 |
| CNN + ECA, mean pool | 0.601 ± 0.023 | 0.859 ± 0.012 | 0.512 ± 0.034 | 0.378 ± 0.014 | 0.525 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 213.0 | 43.0 | 359.8 | 382.2 |
| CNN + ECA, mean pool | 219.8 | 36.2 | 362.0 | 380.0 |
