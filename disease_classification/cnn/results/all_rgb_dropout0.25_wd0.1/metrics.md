# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.638 ± 0.018 | 0.581 ± 0.059 | 0.740 ± 0.057 | 0.800 ± 0.021 | 0.671 ± 0.034 |
| CNN, mean pool | 0.640 ± 0.002 | 0.580 ± 0.015 | 0.747 ± 0.030 | 0.802 ± 0.015 | 0.673 ± 0.005 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 370.0 | 267.0 | 93.8 | 267.2 |
| CNN, mean pool | 369.4 | 267.6 | 91.4 | 269.6 |
