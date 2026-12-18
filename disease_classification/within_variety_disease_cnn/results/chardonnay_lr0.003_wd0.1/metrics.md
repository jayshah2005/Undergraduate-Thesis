# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.565 ± 0.012 | 0.533 ± 0.027 | 0.595 ± 0.021 | 0.556 ± 0.013 | 0.544 ± 0.018 |
| CNN, mean pool | 0.550 ± 0.027 | 0.552 ± 0.054 | 0.548 ± 0.058 | 0.539 ± 0.027 | 0.545 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 65.0 | 57.0 | 51.8 | 76.2 |
| CNN, mean pool | 67.4 | 54.6 | 57.8 | 70.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.642 ± 0.028 | 0.466 ± 0.067 | 0.737 ± 0.074 | 0.497 ± 0.044 | 0.476 ± 0.026 |
| CNN, mean pool | 0.575 ± 0.056 | 0.461 ± 0.088 | 0.637 ± 0.091 | 0.413 ± 0.072 | 0.433 ± 0.062 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.0 | 47.0 | 42.6 | 119.4 |
| CNN, mean pool | 40.6 | 47.4 | 58.8 | 103.2 |
