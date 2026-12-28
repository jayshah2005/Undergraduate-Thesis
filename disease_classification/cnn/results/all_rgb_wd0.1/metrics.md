# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.646 ± 0.009 | 0.592 ± 0.026 | 0.740 ± 0.030 | 0.801 ± 0.012 | 0.681 ± 0.015 |
| CNN, mean pool | 0.641 ± 0.014 | 0.585 ± 0.018 | 0.740 ± 0.018 | 0.799 ± 0.013 | 0.675 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 377.4 | 259.6 | 94.0 | 267.0 |
| CNN, mean pool | 372.6 | 264.4 | 94.0 | 267.0 |
