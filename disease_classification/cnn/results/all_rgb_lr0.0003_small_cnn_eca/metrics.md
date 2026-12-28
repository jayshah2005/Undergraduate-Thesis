# Disease CNN: CNN + ECA, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.648 ± 0.017 | 0.584 ± 0.030 | 0.761 ± 0.020 | 0.812 ± 0.012 | 0.679 ± 0.021 |
| CNN + ECA, mean pool | 0.637 ± 0.021 | 0.569 ± 0.046 | 0.757 ± 0.028 | 0.805 ± 0.009 | 0.666 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 371.8 | 265.2 | 86.2 | 274.8 |
| CNN + ECA, mean pool | 362.6 | 274.4 | 87.8 | 273.2 |
