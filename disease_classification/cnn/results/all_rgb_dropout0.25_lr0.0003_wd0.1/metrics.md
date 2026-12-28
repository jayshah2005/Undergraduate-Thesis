# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.641 ± 0.013 | 0.571 ± 0.026 | 0.765 ± 0.015 | 0.811 ± 0.006 | 0.670 ± 0.018 |
| CNN, mean pool | 0.641 ± 0.016 | 0.572 ± 0.030 | 0.761 ± 0.014 | 0.809 ± 0.007 | 0.670 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 363.8 | 273.2 | 85.0 | 276.0 |
| CNN, mean pool | 364.6 | 272.4 | 86.2 | 274.8 |
