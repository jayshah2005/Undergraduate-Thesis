# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.649 ± 0.009 | 0.581 ± 0.020 | 0.769 ± 0.010 | 0.816 ± 0.004 | 0.679 ± 0.013 |
| CNN, mean pool | 0.636 ± 0.017 | 0.560 ± 0.023 | 0.770 ± 0.026 | 0.812 ± 0.018 | 0.663 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 370.4 | 266.6 | 83.4 | 277.6 |
| CNN, mean pool | 357.0 | 280.0 | 83.0 | 278.0 |
