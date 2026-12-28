# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.626 ± 0.005 | 0.555 ± 0.032 | 0.752 ± 0.051 | 0.799 ± 0.026 | 0.654 ± 0.015 |
| CNN, mean pool | 0.640 ± 0.012 | 0.595 ± 0.028 | 0.718 ± 0.034 | 0.789 ± 0.014 | 0.678 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 353.4 | 283.6 | 89.6 | 271.4 |
| CNN, mean pool | 379.2 | 257.8 | 101.8 | 259.2 |
