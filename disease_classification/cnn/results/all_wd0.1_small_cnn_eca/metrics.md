# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.648 ± 0.026 | 0.603 ± 0.068 | 0.729 ± 0.049 | 0.798 ± 0.011 | 0.684 ± 0.040 |
| CNN + ECA, mean pool | 0.657 ± 0.024 | 0.638 ± 0.079 | 0.691 ± 0.078 | 0.787 ± 0.025 | 0.701 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 383.8 | 253.2 | 97.8 | 263.2 |
| CNN + ECA, mean pool | 406.2 | 230.8 | 111.4 | 249.6 |
