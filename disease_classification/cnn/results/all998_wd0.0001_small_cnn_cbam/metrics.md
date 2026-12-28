# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.645 ± 0.033 | 0.805 ± 0.054 | 0.589 ± 0.060 | 0.405 ± 0.022 | 0.538 ± 0.014 |
| CNN + CBAM, mean pool | 0.639 ± 0.018 | 0.768 ± 0.046 | 0.594 ± 0.024 | 0.395 ± 0.017 | 0.522 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 206.2 | 49.8 | 304.6 | 437.4 |
| CNN + CBAM, mean pool | 196.6 | 59.4 | 301.0 | 441.0 |
