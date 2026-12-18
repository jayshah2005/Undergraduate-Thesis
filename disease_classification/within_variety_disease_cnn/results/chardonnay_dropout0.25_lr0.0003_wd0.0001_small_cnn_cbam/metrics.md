# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.554 ± 0.022 | 0.538 ± 0.110 | 0.569 ± 0.133 | 0.548 ± 0.031 | 0.536 ± 0.046 |
| CNN + CBAM, mean pool | 0.539 ± 0.032 | 0.482 ± 0.122 | 0.594 ± 0.063 | 0.526 ± 0.035 | 0.499 ± 0.085 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 65.6 | 56.4 | 55.2 | 72.8 |
| CNN + CBAM, mean pool | 58.8 | 63.2 | 52.0 | 76.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.592 ± 0.070 | 0.486 ± 0.062 | 0.649 ± 0.131 | 0.444 ± 0.072 | 0.458 ± 0.032 |
| CNN + CBAM, mean pool | 0.531 ± 0.015 | 0.486 ± 0.089 | 0.556 ± 0.052 | 0.371 ± 0.023 | 0.420 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 42.8 | 45.2 | 56.8 | 105.2 |
| CNN + CBAM, mean pool | 42.8 | 45.2 | 72.0 | 90.0 |
