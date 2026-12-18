# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.542 ± 0.019 | 0.511 ± 0.082 | 0.570 ± 0.110 | 0.536 ± 0.033 | 0.519 ± 0.034 |
| CNN, mean pool | 0.545 ± 0.017 | 0.421 ± 0.071 | 0.662 ± 0.038 | 0.542 ± 0.017 | 0.472 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 62.4 | 59.6 | 55.0 | 73.0 |
| CNN, mean pool | 51.4 | 70.6 | 43.2 | 84.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.618 ± 0.027 | 0.511 ± 0.080 | 0.675 ± 0.072 | 0.464 ± 0.029 | 0.483 ± 0.036 |
| CNN, mean pool | 0.626 ± 0.013 | 0.511 ± 0.069 | 0.689 ± 0.053 | 0.473 ± 0.015 | 0.489 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 45.0 | 43.0 | 52.6 | 109.4 |
| CNN, mean pool | 45.0 | 43.0 | 50.4 | 111.6 |
