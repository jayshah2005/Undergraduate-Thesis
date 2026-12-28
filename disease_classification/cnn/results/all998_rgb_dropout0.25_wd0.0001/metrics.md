# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.608 ± 0.012 | 0.838 ± 0.011 | 0.529 ± 0.013 | 0.380 ± 0.009 | 0.523 ± 0.011 |
| CNN, mean pool | 0.592 ± 0.021 | 0.837 ± 0.032 | 0.508 ± 0.033 | 0.370 ± 0.013 | 0.513 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 214.6 | 41.4 | 349.8 | 392.2 |
| CNN, mean pool | 214.2 | 41.8 | 365.2 | 376.8 |
