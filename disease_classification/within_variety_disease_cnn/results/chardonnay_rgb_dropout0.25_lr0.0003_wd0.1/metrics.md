# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.550 ± 0.033 | 0.397 ± 0.040 | 0.697 ± 0.056 | 0.557 ± 0.049 | 0.462 ± 0.037 |
| CNN, mean pool | 0.551 ± 0.026 | 0.472 ± 0.100 | 0.627 ± 0.121 | 0.553 ± 0.039 | 0.502 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 48.4 | 73.6 | 38.8 | 89.2 |
| CNN, mean pool | 57.6 | 64.4 | 47.8 | 80.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.590 ± 0.039 | 0.466 ± 0.124 | 0.658 ± 0.103 | 0.430 ± 0.042 | 0.439 ± 0.065 |
| CNN, mean pool | 0.601 ± 0.028 | 0.450 ± 0.091 | 0.683 ± 0.038 | 0.433 ± 0.046 | 0.440 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.0 | 47.0 | 55.4 | 106.6 |
| CNN, mean pool | 39.6 | 48.4 | 51.4 | 110.6 |
