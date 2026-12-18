# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.528 ± 0.020 | 0.515 ± 0.077 | 0.541 ± 0.094 | 0.518 ± 0.022 | 0.513 ± 0.037 |
| CNN + ECA, mean pool | 0.550 ± 0.018 | 0.480 ± 0.065 | 0.616 ± 0.079 | 0.546 ± 0.028 | 0.508 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 62.8 | 59.2 | 58.8 | 69.2 |
| CNN + ECA, mean pool | 58.6 | 63.4 | 49.2 | 78.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.637 ± 0.016 | 0.493 ± 0.089 | 0.715 ± 0.069 | 0.487 ± 0.019 | 0.486 ± 0.039 |
| CNN + ECA, mean pool | 0.643 ± 0.022 | 0.441 ± 0.056 | 0.753 ± 0.062 | 0.497 ± 0.034 | 0.464 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 43.4 | 44.6 | 46.2 | 115.8 |
| CNN + ECA, mean pool | 38.8 | 49.2 | 40.0 | 122.0 |
