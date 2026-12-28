# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.650 ± 0.014 | 0.590 ± 0.030 | 0.756 ± 0.023 | 0.810 ± 0.010 | 0.682 ± 0.020 |
| CNN + ECA, mean pool | 0.637 ± 0.020 | 0.572 ± 0.046 | 0.752 ± 0.040 | 0.804 ± 0.016 | 0.668 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 375.6 | 261.4 | 88.0 | 273.0 |
| CNN + ECA, mean pool | 364.6 | 272.4 | 89.4 | 271.6 |
