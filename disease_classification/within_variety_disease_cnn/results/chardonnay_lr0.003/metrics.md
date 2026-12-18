# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.554 ± 0.020 | 0.552 ± 0.040 | 0.556 ± 0.048 | 0.543 ± 0.020 | 0.547 ± 0.023 |
| CNN, mean pool | 0.546 ± 0.024 | 0.570 ± 0.061 | 0.523 ± 0.069 | 0.534 ± 0.025 | 0.550 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 67.4 | 54.6 | 56.8 | 71.2 |
| CNN, mean pool | 69.6 | 52.4 | 61.0 | 67.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.611 ± 0.068 | 0.482 ± 0.084 | 0.681 ± 0.121 | 0.467 ± 0.086 | 0.466 ± 0.053 |
| CNN, mean pool | 0.607 ± 0.033 | 0.430 ± 0.120 | 0.704 ± 0.105 | 0.446 ± 0.044 | 0.429 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 42.4 | 45.6 | 51.6 | 110.4 |
| CNN, mean pool | 37.8 | 50.2 | 48.0 | 114.0 |
