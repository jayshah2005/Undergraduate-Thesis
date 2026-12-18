# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.486 ± 0.039 | 0.353 ± 0.168 | 0.587 ± 0.143 | 0.375 ± 0.078 | 0.354 ± 0.136 |
| CNN, mean pool | 0.493 ± 0.061 | 0.464 ± 0.089 | 0.515 ± 0.058 | 0.419 ± 0.068 | 0.440 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 37.8 | 69.2 | 58.2 | 82.8 |
| CNN, mean pool | 49.6 | 57.4 | 68.4 | 72.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.524 ± 0.033 | 0.436 ± 0.153 | 0.630 ± 0.122 | 0.582 ± 0.023 | 0.487 ± 0.105 |
| CNN, mean pool | 0.515 ± 0.024 | 0.459 ± 0.161 | 0.582 ± 0.148 | 0.568 ± 0.013 | 0.495 ± 0.102 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58.8 | 76.2 | 41.8 | 71.2 |
| CNN, mean pool | 62.0 | 73.0 | 47.2 | 65.8 |
