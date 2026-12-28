# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.641 ± 0.005 | 0.580 ± 0.019 | 0.751 ± 0.029 | 0.804 ± 0.013 | 0.673 ± 0.009 |
| CNN + ECA, mean pool | 0.636 ± 0.024 | 0.576 ± 0.043 | 0.743 ± 0.030 | 0.798 ± 0.017 | 0.668 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 369.2 | 267.8 | 90.0 | 271.0 |
| CNN + ECA, mean pool | 366.8 | 270.2 | 92.8 | 268.2 |
