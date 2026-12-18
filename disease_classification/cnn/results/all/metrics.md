# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.645 ± 0.015 | 0.583 ± 0.047 | 0.754 ± 0.054 | 0.809 ± 0.022 | 0.676 ± 0.026 |
| CNN, mean pool | 0.660 ± 0.012 | 0.617 ± 0.043 | 0.736 ± 0.052 | 0.807 ± 0.020 | 0.698 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 371.6 | 265.4 | 88.8 | 272.2 |
| CNN, mean pool | 393.2 | 243.8 | 95.2 | 265.8 |
