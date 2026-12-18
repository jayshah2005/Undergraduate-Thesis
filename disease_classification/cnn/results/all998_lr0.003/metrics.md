# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.644 ± 0.013 | 0.810 ± 0.021 | 0.587 ± 0.023 | 0.404 ± 0.010 | 0.539 ± 0.008 |
| CNN, mean pool | 0.642 ± 0.040 | 0.761 ± 0.022 | 0.601 ± 0.058 | 0.399 ± 0.031 | 0.523 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 207.4 | 48.6 | 306.6 | 435.4 |
| CNN, mean pool | 194.8 | 61.2 | 296.0 | 446.0 |
