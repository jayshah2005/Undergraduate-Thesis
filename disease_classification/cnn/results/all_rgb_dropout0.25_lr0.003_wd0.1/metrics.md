# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.628 ± 0.010 | 0.558 ± 0.043 | 0.751 ± 0.063 | 0.801 ± 0.030 | 0.656 ± 0.023 |
| CNN, mean pool | 0.632 ± 0.013 | 0.581 ± 0.053 | 0.722 ± 0.064 | 0.789 ± 0.021 | 0.667 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 355.6 | 281.4 | 90.0 | 271.0 |
| CNN, mean pool | 370.0 | 267.0 | 100.2 | 260.8 |
