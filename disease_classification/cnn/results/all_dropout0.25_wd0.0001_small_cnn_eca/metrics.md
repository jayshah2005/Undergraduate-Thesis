# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 ± 0.021 | 0.626 ± 0.049 | 0.709 ± 0.036 | 0.792 ± 0.012 | 0.699 ± 0.030 |
| CNN + ECA, mean pool | 0.647 ± 0.018 | 0.601 ± 0.050 | 0.728 ± 0.049 | 0.797 ± 0.018 | 0.684 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 399.0 | 238.0 | 105.0 | 256.0 |
| CNN + ECA, mean pool | 382.8 | 254.2 | 98.2 | 262.8 |
