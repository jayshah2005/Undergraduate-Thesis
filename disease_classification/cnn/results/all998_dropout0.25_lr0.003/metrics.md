# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.647 ± 0.015 | 0.815 ± 0.047 | 0.590 ± 0.027 | 0.407 ± 0.012 | 0.542 ± 0.016 |
| CNN, mean pool | 0.642 ± 0.026 | 0.780 ± 0.082 | 0.595 ± 0.041 | 0.399 ± 0.022 | 0.527 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 208.6 | 47.4 | 304.4 | 437.6 |
| CNN, mean pool | 199.6 | 56.4 | 300.4 | 441.6 |
