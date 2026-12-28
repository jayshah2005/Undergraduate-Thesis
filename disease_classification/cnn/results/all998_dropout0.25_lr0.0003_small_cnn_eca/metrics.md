# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.643 ± 0.013 | 0.807 ± 0.058 | 0.586 ± 0.023 | 0.402 ± 0.013 | 0.536 ± 0.022 |
| CNN + ECA, mean pool | 0.642 ± 0.034 | 0.780 ± 0.048 | 0.594 ± 0.057 | 0.401 ± 0.024 | 0.528 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 206.6 | 49.4 | 307.0 | 435.0 |
| CNN + ECA, mean pool | 199.8 | 56.2 | 301.0 | 441.0 |
