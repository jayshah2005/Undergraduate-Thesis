# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.640 ± 0.019 | 0.830 ± 0.045 | 0.575 ± 0.032 | 0.403 ± 0.015 | 0.542 ± 0.017 |
| CNN + CBAM, mean pool | 0.612 ± 0.023 | 0.802 ± 0.056 | 0.546 ± 0.037 | 0.379 ± 0.018 | 0.514 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 212.6 | 43.4 | 315.4 | 426.6 |
| CNN + CBAM, mean pool | 205.2 | 50.8 | 336.6 | 405.4 |
