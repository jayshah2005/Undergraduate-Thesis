# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.642 ± 0.010 | 0.569 ± 0.025 | 0.771 ± 0.019 | 0.815 ± 0.008 | 0.669 ± 0.016 |
| CNN, mean pool | 0.642 ± 0.014 | 0.562 ± 0.026 | 0.782 ± 0.020 | 0.820 ± 0.011 | 0.667 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 362.2 | 274.8 | 82.6 | 278.4 |
| CNN, mean pool | 358.2 | 278.8 | 78.8 | 282.2 |
