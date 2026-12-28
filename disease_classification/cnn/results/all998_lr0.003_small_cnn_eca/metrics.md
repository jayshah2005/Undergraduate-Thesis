# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.651 ± 0.027 | 0.795 ± 0.080 | 0.602 ± 0.054 | 0.408 ± 0.020 | 0.538 ± 0.025 |
| CNN + ECA, mean pool | 0.626 ± 0.031 | 0.809 ± 0.056 | 0.563 ± 0.046 | 0.391 ± 0.023 | 0.526 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 203.4 | 52.6 | 295.6 | 446.4 |
| CNN + ECA, mean pool | 207.2 | 48.8 | 324.2 | 417.8 |
