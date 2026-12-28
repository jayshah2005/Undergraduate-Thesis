# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.652 ± 0.010 | 0.594 ± 0.020 | 0.753 ± 0.009 | 0.810 ± 0.003 | 0.685 ± 0.013 |
| CNN + ECA, mean pool | 0.653 ± 0.017 | 0.608 ± 0.026 | 0.734 ± 0.018 | 0.801 ± 0.013 | 0.691 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 378.6 | 258.4 | 89.0 | 272.0 |
| CNN + ECA, mean pool | 387.0 | 250.0 | 96.0 | 265.0 |
