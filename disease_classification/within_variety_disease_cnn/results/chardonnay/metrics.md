# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.535 ± 0.030 | 0.582 ± 0.065 | 0.491 ± 0.108 | 0.525 ± 0.032 | 0.549 ± 0.023 |
| CNN, mean pool | 0.548 ± 0.023 | 0.559 ± 0.084 | 0.537 ± 0.076 | 0.536 ± 0.023 | 0.545 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 71.0 | 51.0 | 65.2 | 62.8 |
| CNN, mean pool | 68.2 | 53.8 | 59.2 | 68.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.542 ± 0.071 | 0.443 ± 0.073 | 0.596 ± 0.132 | 0.383 ± 0.060 | 0.405 ± 0.044 |
| CNN, mean pool | 0.564 ± 0.052 | 0.486 ± 0.101 | 0.606 ± 0.135 | 0.408 ± 0.029 | 0.438 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 39.0 | 49.0 | 65.4 | 96.6 |
| CNN, mean pool | 42.8 | 45.2 | 63.8 | 98.2 |
