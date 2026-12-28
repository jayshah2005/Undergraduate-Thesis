# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.605 ± 0.028 | 0.844 ± 0.031 | 0.523 ± 0.044 | 0.380 ± 0.016 | 0.523 ± 0.014 |
| CNN + ECA, mean pool | 0.604 ± 0.019 | 0.842 ± 0.038 | 0.522 ± 0.037 | 0.378 ± 0.008 | 0.522 ± 0.004 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 216.0 | 40.0 | 354.0 | 388.0 |
| CNN + ECA, mean pool | 215.6 | 40.4 | 354.8 | 387.2 |
