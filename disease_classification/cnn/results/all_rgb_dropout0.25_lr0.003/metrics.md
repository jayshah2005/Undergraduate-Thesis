# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.633 ± 0.010 | 0.574 ± 0.045 | 0.738 ± 0.058 | 0.796 ± 0.021 | 0.665 ± 0.022 |
| CNN, mean pool | 0.636 ± 0.017 | 0.578 ± 0.043 | 0.739 ± 0.034 | 0.796 ± 0.011 | 0.669 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 365.4 | 271.6 | 94.6 | 266.4 |
| CNN, mean pool | 368.0 | 269.0 | 94.4 | 266.6 |
