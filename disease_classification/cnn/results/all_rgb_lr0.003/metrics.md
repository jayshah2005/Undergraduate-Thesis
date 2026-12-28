# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.645 ± 0.011 | 0.590 ± 0.037 | 0.741 ± 0.041 | 0.802 ± 0.015 | 0.679 ± 0.020 |
| CNN, mean pool | 0.641 ± 0.009 | 0.584 ± 0.028 | 0.742 ± 0.030 | 0.800 ± 0.012 | 0.675 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 376.0 | 261.0 | 93.6 | 267.4 |
| CNN, mean pool | 372.0 | 265.0 | 93.2 | 267.8 |
