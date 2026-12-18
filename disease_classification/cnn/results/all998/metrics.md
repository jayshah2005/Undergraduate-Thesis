# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.645 ± 0.012 | 0.817 ± 0.075 | 0.585 ± 0.023 | 0.404 ± 0.015 | 0.541 ± 0.028 |
| CNN, mean pool | 0.653 ± 0.032 | 0.816 ± 0.046 | 0.597 ± 0.049 | 0.413 ± 0.025 | 0.548 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 209.2 | 46.8 | 307.6 | 434.4 |
| CNN, mean pool | 209.0 | 47.0 | 299.0 | 443.0 |
