# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.620 ± 0.016 | 0.843 ± 0.035 | 0.543 ± 0.021 | 0.389 ± 0.013 | 0.532 ± 0.017 |
| CNN + CBAM, mean pool | 0.612 ± 0.039 | 0.811 ± 0.066 | 0.544 ± 0.063 | 0.381 ± 0.025 | 0.518 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 215.8 | 40.2 | 338.8 | 403.2 |
| CNN + CBAM, mean pool | 207.6 | 48.4 | 338.4 | 403.6 |
