# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.648 ± 0.014 | 0.731 ± 0.073 | 0.619 ± 0.034 | 0.398 ± 0.013 | 0.515 ± 0.026 |
| CNN + ECA, mean pool | 0.649 ± 0.011 | 0.770 ± 0.065 | 0.608 ± 0.033 | 0.404 ± 0.008 | 0.529 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 187.2 | 68.8 | 282.6 | 459.4 |
| CNN + ECA, mean pool | 197.0 | 59.0 | 291.0 | 451.0 |
