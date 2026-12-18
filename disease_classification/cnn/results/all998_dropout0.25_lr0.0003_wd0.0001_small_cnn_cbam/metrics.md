# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.653 ± 0.006 | 0.820 ± 0.060 | 0.596 ± 0.021 | 0.412 ± 0.008 | 0.548 ± 0.020 |
| CNN + CBAM, mean pool | 0.656 ± 0.012 | 0.774 ± 0.092 | 0.615 ± 0.044 | 0.410 ± 0.008 | 0.535 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 210.0 | 46.0 | 300.0 | 442.0 |
| CNN + CBAM, mean pool | 198.2 | 57.8 | 285.4 | 456.6 |
