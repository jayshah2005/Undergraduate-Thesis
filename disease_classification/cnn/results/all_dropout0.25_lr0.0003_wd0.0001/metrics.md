# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.653 ± 0.030 | 0.605 ± 0.085 | 0.737 ± 0.073 | 0.806 ± 0.026 | 0.687 ± 0.050 |
| CNN, mean pool | 0.651 ± 0.020 | 0.602 ± 0.055 | 0.736 ± 0.047 | 0.802 ± 0.014 | 0.686 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 385.4 | 251.6 | 94.8 | 266.2 |
| CNN, mean pool | 383.4 | 253.6 | 95.2 | 265.8 |
