# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.609 ± 0.037 | 0.827 ± 0.047 | 0.534 ± 0.063 | 0.381 ± 0.022 | 0.521 ± 0.017 |
| CNN + CBAM, mean pool | 0.601 ± 0.038 | 0.849 ± 0.047 | 0.516 ± 0.063 | 0.378 ± 0.021 | 0.523 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 211.6 | 44.4 | 346.0 | 396.0 |
| CNN + CBAM, mean pool | 217.4 | 38.6 | 359.4 | 382.6 |
