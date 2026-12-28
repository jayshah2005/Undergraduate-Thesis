# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.646 ± 0.011 | 0.604 ± 0.024 | 0.721 ± 0.029 | 0.793 ± 0.013 | 0.685 ± 0.014 |
| CNN, mean pool | 0.635 ± 0.004 | 0.570 ± 0.012 | 0.749 ± 0.021 | 0.801 ± 0.011 | 0.666 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 384.8 | 252.2 | 100.8 | 260.2 |
| CNN, mean pool | 363.2 | 273.8 | 90.6 | 270.4 |
