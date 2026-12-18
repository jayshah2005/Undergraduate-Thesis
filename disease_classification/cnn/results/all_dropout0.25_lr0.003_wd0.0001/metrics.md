# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.653 ± 0.021 | 0.635 ± 0.060 | 0.686 ± 0.051 | 0.782 ± 0.014 | 0.699 ± 0.034 |
| CNN, mean pool | 0.656 ± 0.002 | 0.608 ± 0.024 | 0.740 ± 0.042 | 0.806 ± 0.019 | 0.692 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 404.2 | 232.8 | 113.4 | 247.6 |
| CNN, mean pool | 387.2 | 249.8 | 93.8 | 267.2 |
