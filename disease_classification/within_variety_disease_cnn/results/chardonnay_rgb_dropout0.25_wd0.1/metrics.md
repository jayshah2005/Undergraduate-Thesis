# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.543 ± 0.012 | 0.482 ± 0.144 | 0.602 ± 0.137 | 0.539 ± 0.019 | 0.497 ± 0.084 |
| CNN, mean pool | 0.552 ± 0.013 | 0.556 ± 0.085 | 0.548 ± 0.080 | 0.541 ± 0.015 | 0.545 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58.8 | 63.2 | 51.0 | 77.0 |
| CNN, mean pool | 67.8 | 54.2 | 57.8 | 70.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.618 ± 0.018 | 0.475 ± 0.088 | 0.696 ± 0.064 | 0.460 ± 0.020 | 0.464 ± 0.050 |
| CNN, mean pool | 0.626 ± 0.039 | 0.455 ± 0.029 | 0.720 ± 0.053 | 0.472 ± 0.052 | 0.462 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.8 | 46.2 | 49.2 | 112.8 |
| CNN, mean pool | 40.0 | 48.0 | 45.4 | 116.6 |
