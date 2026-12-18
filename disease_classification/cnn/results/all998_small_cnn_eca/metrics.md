# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.648 ± 0.014 | 0.784 ± 0.082 | 0.602 ± 0.041 | 0.405 ± 0.011 | 0.533 ± 0.024 |
| CNN + ECA, mean pool | 0.648 ± 0.025 | 0.814 ± 0.036 | 0.590 ± 0.033 | 0.407 ± 0.021 | 0.543 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 200.8 | 55.2 | 295.6 | 446.4 |
| CNN + ECA, mean pool | 208.4 | 47.6 | 304.0 | 438.0 |
