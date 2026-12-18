# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.640 ± 0.018 | 0.817 ± 0.051 | 0.578 ± 0.015 | 0.401 ± 0.018 | 0.538 ± 0.026 |
| CNN + CBAM, mean pool | 0.632 ± 0.022 | 0.810 ± 0.065 | 0.570 ± 0.039 | 0.394 ± 0.018 | 0.530 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 209.2 | 46.8 | 312.8 | 429.2 |
| CNN + CBAM, mean pool | 207.4 | 48.6 | 319.0 | 423.0 |
