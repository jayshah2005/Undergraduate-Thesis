# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.662 ± 0.019 | 0.787 ± 0.047 | 0.619 ± 0.030 | 0.416 ± 0.017 | 0.544 ± 0.021 |
| CNN + ECA, mean pool | 0.674 ± 0.026 | 0.769 ± 0.053 | 0.642 ± 0.043 | 0.427 ± 0.025 | 0.548 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 201.4 | 54.6 | 282.8 | 459.2 |
| CNN + ECA, mean pool | 196.8 | 59.2 | 265.8 | 476.2 |
