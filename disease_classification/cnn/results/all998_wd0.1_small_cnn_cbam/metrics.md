# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.647 ± 0.029 | 0.784 ± 0.092 | 0.599 ± 0.063 | 0.404 ± 0.020 | 0.532 ± 0.024 |
| CNN + CBAM, mean pool | 0.652 ± 0.025 | 0.793 ± 0.064 | 0.603 ± 0.024 | 0.408 ± 0.025 | 0.538 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 200.8 | 55.2 | 297.4 | 444.6 |
| CNN + CBAM, mean pool | 203.0 | 53.0 | 294.6 | 447.4 |
