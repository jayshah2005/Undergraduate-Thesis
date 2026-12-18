# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.645 ± 0.011 | 0.594 ± 0.052 | 0.734 ± 0.071 | 0.800 ± 0.029 | 0.680 ± 0.023 |
| CNN, mean pool | 0.646 ± 0.019 | 0.594 ± 0.044 | 0.738 ± 0.037 | 0.801 ± 0.014 | 0.681 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 378.4 | 258.6 | 96.0 | 265.0 |
| CNN, mean pool | 378.4 | 258.6 | 94.6 | 266.4 |
