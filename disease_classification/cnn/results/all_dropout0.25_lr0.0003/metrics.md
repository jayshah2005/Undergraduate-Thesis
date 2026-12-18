# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.659 ± 0.022 | 0.619 ± 0.051 | 0.729 ± 0.044 | 0.802 ± 0.018 | 0.697 ± 0.030 |
| CNN, mean pool | 0.650 ± 0.030 | 0.598 ± 0.062 | 0.740 ± 0.046 | 0.803 ± 0.018 | 0.684 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 394.0 | 243.0 | 97.8 | 263.2 |
| CNN, mean pool | 381.2 | 255.8 | 93.8 | 267.2 |
