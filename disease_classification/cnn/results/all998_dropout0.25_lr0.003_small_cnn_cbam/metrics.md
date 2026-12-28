# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.656 ± 0.020 | 0.815 ± 0.054 | 0.601 ± 0.029 | 0.414 ± 0.018 | 0.548 ± 0.025 |
| CNN + CBAM, mean pool | 0.633 ± 0.022 | 0.795 ± 0.075 | 0.578 ± 0.032 | 0.394 ± 0.020 | 0.526 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 208.6 | 47.4 | 296.0 | 446.0 |
| CNN + CBAM, mean pool | 203.4 | 52.6 | 313.2 | 428.8 |
