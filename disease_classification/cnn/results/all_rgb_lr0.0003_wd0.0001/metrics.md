# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.649 ± 0.003 | 0.585 ± 0.013 | 0.763 ± 0.021 | 0.814 ± 0.011 | 0.680 ± 0.006 |
| CNN, mean pool | 0.633 ± 0.020 | 0.554 ± 0.035 | 0.773 ± 0.021 | 0.812 ± 0.014 | 0.658 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 372.6 | 264.4 | 85.4 | 275.6 |
| CNN, mean pool | 353.0 | 284.0 | 81.8 | 279.2 |
