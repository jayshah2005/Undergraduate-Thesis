# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.533 ± 0.020 | 0.392 ± 0.048 | 0.667 ± 0.021 | 0.528 ± 0.028 | 0.449 ± 0.040 |
| CNN + ECA, mean pool | 0.545 ± 0.015 | 0.441 ± 0.092 | 0.644 ± 0.069 | 0.541 ± 0.018 | 0.482 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 47.8 | 74.2 | 42.6 | 85.4 |
| CNN + ECA, mean pool | 53.8 | 68.2 | 45.6 | 82.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.597 ± 0.032 | 0.523 ± 0.066 | 0.637 ± 0.070 | 0.441 ± 0.031 | 0.476 ± 0.032 |
| CNN + ECA, mean pool | 0.639 ± 0.012 | 0.405 ± 0.128 | 0.767 ± 0.081 | 0.487 ± 0.018 | 0.432 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 46.0 | 42.0 | 58.8 | 103.2 |
| CNN + ECA, mean pool | 35.6 | 52.4 | 37.8 | 124.2 |
