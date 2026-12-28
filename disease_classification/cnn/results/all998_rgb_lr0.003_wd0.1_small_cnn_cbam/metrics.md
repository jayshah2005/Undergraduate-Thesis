# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.593 ± 0.027 | 0.843 ± 0.052 | 0.507 ± 0.039 | 0.372 ± 0.019 | 0.515 ± 0.023 |
| CNN + CBAM, mean pool | 0.591 ± 0.020 | 0.826 ± 0.061 | 0.510 ± 0.039 | 0.368 ± 0.012 | 0.508 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 215.8 | 40.2 | 365.6 | 376.4 |
| CNN + CBAM, mean pool | 211.4 | 44.6 | 363.8 | 378.2 |
