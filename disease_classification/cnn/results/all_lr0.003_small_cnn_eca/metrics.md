# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 ± 0.017 | 0.627 ± 0.042 | 0.706 ± 0.036 | 0.790 ± 0.012 | 0.698 ± 0.024 |
| CNN + ECA, mean pool | 0.649 ± 0.018 | 0.601 ± 0.044 | 0.734 ± 0.040 | 0.800 ± 0.017 | 0.686 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 399.4 | 237.6 | 106.2 | 254.8 |
| CNN + ECA, mean pool | 383.0 | 254.0 | 96.2 | 264.8 |
