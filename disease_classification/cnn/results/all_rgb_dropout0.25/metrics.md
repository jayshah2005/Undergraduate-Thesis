# Disease CNN: CNN, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.650 ± 0.014 | 0.599 ± 0.047 | 0.739 ± 0.048 | 0.803 ± 0.017 | 0.685 ± 0.024 |
| CNN, mean pool | 0.651 ± 0.015 | 0.599 ± 0.035 | 0.742 ± 0.030 | 0.804 ± 0.012 | 0.686 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 381.8 | 255.2 | 94.2 | 266.8 |
| CNN, mean pool | 381.4 | 255.6 | 93.2 | 267.8 |
