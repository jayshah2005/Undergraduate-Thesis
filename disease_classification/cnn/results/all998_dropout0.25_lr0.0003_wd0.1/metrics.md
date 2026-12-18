# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.663 ± 0.023 | 0.843 ± 0.052 | 0.601 ± 0.046 | 0.423 ± 0.016 | 0.562 ± 0.013 |
| CNN, mean pool | 0.652 ± 0.028 | 0.802 ± 0.080 | 0.599 ± 0.044 | 0.409 ± 0.025 | 0.541 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 215.8 | 40.2 | 296.0 | 446.0 |
| CNN, mean pool | 205.4 | 50.6 | 297.2 | 444.8 |
