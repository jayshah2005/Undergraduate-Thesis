# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.487 ± 0.091 | 0.415 ± 0.100 | 0.496 ± 0.105 | 0.088 ± 0.021 | 0.145 ± 0.033 |
| CNN, mean pool | 0.526 ± 0.041 | 0.385 ± 0.090 | 0.542 ± 0.052 | 0.088 ± 0.016 | 0.143 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.8 | 15.2 | 113.0 | 111.0 |
| CNN, mean pool | 10.0 | 16.0 | 102.6 | 121.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.482 ± 0.033 | 0.438 ± 0.053 | 0.582 ± 0.055 | 0.701 ± 0.031 | 0.538 ± 0.046 |
| CNN, mean pool | 0.490 ± 0.064 | 0.434 ± 0.102 | 0.616 ± 0.086 | 0.715 ± 0.049 | 0.536 ± 0.085 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 75.8 | 97.2 | 32.2 | 44.8 |
| CNN, mean pool | 75.0 | 98.0 | 29.6 | 47.4 |
