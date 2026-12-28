# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.652 ± 0.010 | 0.596 ± 0.015 | 0.751 ± 0.016 | 0.808 ± 0.009 | 0.686 ± 0.011 |
| CNN + ECA, mean pool | 0.651 ± 0.008 | 0.594 ± 0.021 | 0.752 ± 0.021 | 0.809 ± 0.009 | 0.685 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 379.8 | 257.2 | 90.0 | 271.0 |
| CNN + ECA, mean pool | 378.6 | 258.4 | 89.6 | 271.4 |
