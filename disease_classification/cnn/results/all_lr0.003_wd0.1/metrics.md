# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.640 ± 0.026 | 0.593 ± 0.066 | 0.722 ± 0.058 | 0.792 ± 0.023 | 0.676 ± 0.042 |
| CNN, mean pool | 0.643 ± 0.025 | 0.583 ± 0.060 | 0.748 ± 0.060 | 0.805 ± 0.026 | 0.674 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 378.0 | 259.0 | 100.2 | 260.8 |
| CNN, mean pool | 371.2 | 265.8 | 90.8 | 270.2 |
