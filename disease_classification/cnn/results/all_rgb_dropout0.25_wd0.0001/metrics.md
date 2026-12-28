# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.654 ± 0.005 | 0.610 ± 0.012 | 0.731 ± 0.029 | 0.800 ± 0.015 | 0.692 ± 0.004 |
| CNN, mean pool | 0.634 ± 0.014 | 0.589 ± 0.037 | 0.715 ± 0.031 | 0.785 ± 0.010 | 0.672 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 388.8 | 248.2 | 97.2 | 263.8 |
| CNN, mean pool | 375.0 | 262.0 | 103.0 | 258.0 |
