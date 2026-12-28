# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.586 ± 0.025 | 0.825 ± 0.043 | 0.504 ± 0.048 | 0.365 ± 0.012 | 0.506 ± 0.007 |
| CNN, mean pool | 0.592 ± 0.014 | 0.841 ± 0.019 | 0.506 ± 0.020 | 0.370 ± 0.009 | 0.514 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 211.2 | 44.8 | 368.0 | 374.0 |
| CNN, mean pool | 215.2 | 40.8 | 366.4 | 375.6 |
