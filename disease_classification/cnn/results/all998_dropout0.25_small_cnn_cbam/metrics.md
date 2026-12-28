# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.635 ± 0.012 | 0.796 ± 0.059 | 0.579 ± 0.026 | 0.395 ± 0.011 | 0.527 ± 0.020 |
| CNN + CBAM, mean pool | 0.630 ± 0.021 | 0.817 ± 0.104 | 0.566 ± 0.061 | 0.394 ± 0.010 | 0.530 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 203.8 | 52.2 | 312.2 | 429.8 |
| CNN + CBAM, mean pool | 209.2 | 46.8 | 322.2 | 419.8 |
