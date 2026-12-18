# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.637 ± 0.010 | 0.845 ± 0.052 | 0.566 ± 0.019 | 0.401 ± 0.010 | 0.544 ± 0.019 |
| CNN, mean pool | 0.645 ± 0.033 | 0.794 ± 0.065 | 0.594 ± 0.047 | 0.404 ± 0.028 | 0.535 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 216.2 | 39.8 | 322.2 | 419.8 |
| CNN, mean pool | 203.2 | 52.8 | 301.0 | 441.0 |
