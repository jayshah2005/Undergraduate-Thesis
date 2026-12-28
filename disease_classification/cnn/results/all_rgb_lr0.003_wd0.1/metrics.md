# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.642 ± 0.002 | 0.582 ± 0.009 | 0.748 ± 0.019 | 0.804 ± 0.010 | 0.675 ± 0.003 |
| CNN, mean pool | 0.645 ± 0.015 | 0.590 ± 0.034 | 0.741 ± 0.033 | 0.801 ± 0.015 | 0.679 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 370.8 | 266.2 | 90.8 | 270.2 |
| CNN, mean pool | 375.8 | 261.2 | 93.4 | 267.6 |
