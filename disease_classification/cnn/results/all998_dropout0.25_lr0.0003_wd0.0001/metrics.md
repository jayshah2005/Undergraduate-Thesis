# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.655 ± 0.027 | 0.845 ± 0.047 | 0.590 ± 0.049 | 0.417 ± 0.019 | 0.557 ± 0.014 |
| CNN, mean pool | 0.651 ± 0.032 | 0.797 ± 0.062 | 0.601 ± 0.046 | 0.409 ± 0.028 | 0.540 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 216.2 | 39.8 | 304.2 | 437.8 |
| CNN, mean pool | 204.0 | 52.0 | 296.0 | 446.0 |
