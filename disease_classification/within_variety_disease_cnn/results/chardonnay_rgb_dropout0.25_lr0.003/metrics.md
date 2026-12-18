# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.554 ± 0.010 | 0.510 ± 0.076 | 0.597 ± 0.086 | 0.549 ± 0.018 | 0.525 ± 0.035 |
| CNN, mean pool | 0.547 ± 0.017 | 0.495 ± 0.059 | 0.597 ± 0.056 | 0.540 ± 0.020 | 0.515 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 62.2 | 59.8 | 51.6 | 76.4 |
| CNN, mean pool | 60.4 | 61.6 | 51.6 | 76.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.605 ± 0.022 | 0.523 ± 0.082 | 0.649 ± 0.077 | 0.450 ± 0.017 | 0.480 ± 0.029 |
| CNN, mean pool | 0.619 ± 0.018 | 0.516 ± 0.063 | 0.675 ± 0.059 | 0.465 ± 0.019 | 0.487 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 46.0 | 42.0 | 56.8 | 105.2 |
| CNN, mean pool | 45.4 | 42.6 | 52.6 | 109.4 |
