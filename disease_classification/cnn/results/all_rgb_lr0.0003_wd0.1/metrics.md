# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.648 ± 0.007 | 0.583 ± 0.012 | 0.762 ± 0.020 | 0.812 ± 0.011 | 0.679 ± 0.008 |
| CNN, mean pool | 0.640 ± 0.011 | 0.571 ± 0.032 | 0.762 ± 0.041 | 0.810 ± 0.019 | 0.669 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 371.2 | 265.8 | 85.8 | 275.2 |
| CNN, mean pool | 363.6 | 273.4 | 86.0 | 275.0 |
