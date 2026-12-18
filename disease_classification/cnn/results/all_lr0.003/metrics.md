# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.647 ± 0.020 | 0.619 ± 0.049 | 0.696 ± 0.044 | 0.783 ± 0.015 | 0.690 ± 0.028 |
| CNN, mean pool | 0.651 ± 0.023 | 0.604 ± 0.069 | 0.735 ± 0.070 | 0.803 ± 0.024 | 0.687 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 394.4 | 242.6 | 109.6 | 251.4 |
| CNN, mean pool | 384.6 | 252.4 | 95.6 | 265.4 |
