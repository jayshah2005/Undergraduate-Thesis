# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.643 ± 0.032 | 0.582 ± 0.073 | 0.752 ± 0.043 | 0.806 ± 0.010 | 0.673 ± 0.048 |
| CNN, mean pool | 0.664 ± 0.012 | 0.620 ± 0.038 | 0.741 ± 0.049 | 0.810 ± 0.022 | 0.701 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 370.6 | 266.4 | 89.6 | 271.4 |
| CNN, mean pool | 395.0 | 242.0 | 93.6 | 267.4 |
