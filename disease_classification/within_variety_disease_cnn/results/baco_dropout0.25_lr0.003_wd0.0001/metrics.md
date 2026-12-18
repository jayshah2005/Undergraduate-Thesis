# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.548 ± 0.047 | 0.544 ± 0.043 | 0.550 ± 0.076 | 0.481 ± 0.044 | 0.510 ± 0.037 |
| CNN, mean pool | 0.535 ± 0.055 | 0.514 ± 0.144 | 0.552 ± 0.186 | 0.474 ± 0.042 | 0.482 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58.2 | 48.8 | 63.4 | 77.6 |
| CNN, mean pool | 55.0 | 52.0 | 63.2 | 77.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.498 ± 0.048 | 0.422 ± 0.175 | 0.588 ± 0.162 | 0.551 ± 0.058 | 0.463 ± 0.116 |
| CNN, mean pool | 0.491 ± 0.012 | 0.416 ± 0.061 | 0.581 ± 0.073 | 0.543 ± 0.016 | 0.469 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57.0 | 78.0 | 46.6 | 66.4 |
| CNN, mean pool | 56.2 | 78.8 | 47.4 | 65.6 |
