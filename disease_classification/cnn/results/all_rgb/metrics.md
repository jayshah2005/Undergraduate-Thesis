# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.648 ± 0.011 | 0.602 ± 0.039 | 0.729 ± 0.041 | 0.797 ± 0.014 | 0.685 ± 0.020 |
| CNN, mean pool | 0.640 ± 0.003 | 0.582 ± 0.010 | 0.741 ± 0.010 | 0.799 ± 0.003 | 0.673 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 383.6 | 253.4 | 98.0 | 263.0 |
| CNN, mean pool | 370.8 | 266.2 | 93.4 | 267.6 |
