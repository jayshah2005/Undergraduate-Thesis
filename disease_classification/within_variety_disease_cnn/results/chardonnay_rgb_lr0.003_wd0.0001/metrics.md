# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.549 ± 0.020 | 0.393 ± 0.087 | 0.697 ± 0.084 | 0.555 ± 0.035 | 0.456 ± 0.058 |
| CNN, mean pool | 0.551 ± 0.026 | 0.549 ± 0.045 | 0.553 ± 0.078 | 0.542 ± 0.030 | 0.544 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 48.0 | 74.0 | 38.8 | 89.2 |
| CNN, mean pool | 67.0 | 55.0 | 57.2 | 70.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.610 ± 0.023 | 0.464 ± 0.114 | 0.690 ± 0.062 | 0.447 ± 0.036 | 0.451 ± 0.067 |
| CNN, mean pool | 0.627 ± 0.022 | 0.511 ± 0.079 | 0.690 ± 0.064 | 0.475 ± 0.026 | 0.489 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40.8 | 47.2 | 50.2 | 111.8 |
| CNN, mean pool | 45.0 | 43.0 | 50.2 | 111.8 |
