# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 ± 0.017 | 0.630 ± 0.059 | 0.701 ± 0.069 | 0.790 ± 0.025 | 0.699 ± 0.029 |
| CNN + ECA, mean pool | 0.646 ± 0.011 | 0.605 ± 0.043 | 0.719 ± 0.064 | 0.794 ± 0.026 | 0.685 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 401.6 | 235.4 | 108.0 | 253.0 |
| CNN + ECA, mean pool | 385.2 | 251.8 | 101.4 | 259.6 |
