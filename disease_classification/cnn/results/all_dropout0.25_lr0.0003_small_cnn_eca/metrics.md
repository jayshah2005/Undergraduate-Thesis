# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.654 ± 0.015 | 0.610 ± 0.034 | 0.733 ± 0.026 | 0.801 ± 0.010 | 0.692 ± 0.021 |
| CNN + ECA, mean pool | 0.654 ± 0.018 | 0.619 ± 0.069 | 0.715 ± 0.076 | 0.796 ± 0.025 | 0.694 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 388.4 | 248.6 | 96.4 | 264.6 |
| CNN + ECA, mean pool | 394.2 | 242.8 | 102.8 | 258.2 |
