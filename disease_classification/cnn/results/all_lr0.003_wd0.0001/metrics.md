# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.632 ± 0.021 | 0.577 ± 0.072 | 0.728 ± 0.075 | 0.792 ± 0.025 | 0.665 ± 0.037 |
| CNN, mean pool | 0.661 ± 0.011 | 0.622 ± 0.033 | 0.730 ± 0.047 | 0.803 ± 0.019 | 0.700 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 367.8 | 269.2 | 98.2 | 262.8 |
| CNN, mean pool | 396.0 | 241.0 | 97.6 | 263.4 |
