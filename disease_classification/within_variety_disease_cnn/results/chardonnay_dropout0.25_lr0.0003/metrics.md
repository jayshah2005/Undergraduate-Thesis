# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.514 ± 0.028 | 0.549 ± 0.093 | 0.481 ± 0.087 | 0.502 ± 0.030 | 0.522 ± 0.054 |
| CNN, mean pool | 0.526 ± 0.013 | 0.544 ± 0.066 | 0.508 ± 0.062 | 0.513 ± 0.014 | 0.527 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67.0 | 55.0 | 66.4 | 61.6 |
| CNN, mean pool | 66.4 | 55.6 | 63.0 | 65.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.559 ± 0.049 | 0.466 ± 0.094 | 0.610 ± 0.119 | 0.401 ± 0.045 | 0.424 ± 0.032 |
| CNN, mean pool | 0.589 ± 0.077 | 0.407 ± 0.063 | 0.688 ± 0.144 | 0.433 ± 0.076 | 0.411 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.0 | 47.0 | 63.2 | 98.8 |
| CNN, mean pool | 35.8 | 52.2 | 50.6 | 111.4 |
