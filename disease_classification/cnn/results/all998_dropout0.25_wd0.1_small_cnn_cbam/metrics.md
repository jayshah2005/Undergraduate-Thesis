# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.640 ± 0.018 | 0.810 ± 0.030 | 0.582 ± 0.025 | 0.401 ± 0.014 | 0.536 ± 0.016 |
| CNN + CBAM, mean pool | 0.649 ± 0.018 | 0.803 ± 0.035 | 0.596 ± 0.023 | 0.407 ± 0.016 | 0.540 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 207.4 | 48.6 | 310.2 | 431.8 |
| CNN + CBAM, mean pool | 205.6 | 50.4 | 299.8 | 442.2 |
