# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.475 ± 0.064 | 0.385 ± 0.125 | 0.486 ± 0.085 | 0.078 ± 0.015 | 0.130 ± 0.027 |
| CNN, mean pool | 0.514 ± 0.069 | 0.362 ± 0.093 | 0.531 ± 0.085 | 0.082 ± 0.012 | 0.133 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10.0 | 16.0 | 115.2 | 108.8 |
| CNN, mean pool | 9.4 | 16.6 | 105.0 | 119.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.478 ± 0.034 | 0.437 ± 0.062 | 0.571 ± 0.063 | 0.696 ± 0.024 | 0.535 ± 0.049 |
| CNN, mean pool | 0.483 ± 0.031 | 0.420 ± 0.058 | 0.626 ± 0.043 | 0.715 ± 0.020 | 0.527 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 75.6 | 97.4 | 33.0 | 44.0 |
| CNN, mean pool | 72.6 | 100.4 | 28.8 | 48.2 |
