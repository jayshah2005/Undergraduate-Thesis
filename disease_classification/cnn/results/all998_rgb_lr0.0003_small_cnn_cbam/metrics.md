# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.618 ± 0.015 | 0.858 ± 0.028 | 0.536 ± 0.023 | 0.390 ± 0.010 | 0.536 ± 0.011 |
| CNN + CBAM, mean pool | 0.626 ± 0.013 | 0.845 ± 0.025 | 0.551 ± 0.026 | 0.394 ± 0.007 | 0.537 ± 0.004 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 219.6 | 36.4 | 344.4 | 397.6 |
| CNN + CBAM, mean pool | 216.2 | 39.8 | 333.2 | 408.8 |
