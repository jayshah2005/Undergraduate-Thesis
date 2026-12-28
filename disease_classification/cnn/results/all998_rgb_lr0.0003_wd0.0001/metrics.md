# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.610 ± 0.006 | 0.885 ± 0.008 | 0.515 ± 0.009 | 0.386 ± 0.004 | 0.538 ± 0.004 |
| CNN, mean pool | 0.629 ± 0.021 | 0.851 ± 0.042 | 0.553 ± 0.039 | 0.397 ± 0.013 | 0.541 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 226.6 | 29.4 | 359.8 | 382.2 |
| CNN, mean pool | 217.8 | 38.2 | 331.6 | 410.4 |
