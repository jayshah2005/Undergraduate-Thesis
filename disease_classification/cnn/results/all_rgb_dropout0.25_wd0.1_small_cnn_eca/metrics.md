# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.639 ± 0.014 | 0.580 ± 0.035 | 0.745 ± 0.024 | 0.801 ± 0.007 | 0.672 ± 0.022 |
| CNN + ECA, mean pool | 0.639 ± 0.008 | 0.577 ± 0.013 | 0.748 ± 0.020 | 0.802 ± 0.011 | 0.671 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 369.2 | 267.8 | 92.0 | 269.0 |
| CNN + ECA, mean pool | 367.6 | 269.4 | 91.0 | 270.0 |
