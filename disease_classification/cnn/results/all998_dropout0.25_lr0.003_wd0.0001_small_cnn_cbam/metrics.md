# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.642 ± 0.019 | 0.832 ± 0.062 | 0.577 ± 0.042 | 0.405 ± 0.011 | 0.544 ± 0.014 |
| CNN + CBAM, mean pool | 0.658 ± 0.026 | 0.822 ± 0.071 | 0.601 ± 0.032 | 0.416 ± 0.026 | 0.552 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 213.0 | 43.0 | 313.8 | 428.2 |
| CNN + CBAM, mean pool | 210.4 | 45.6 | 295.8 | 446.2 |
