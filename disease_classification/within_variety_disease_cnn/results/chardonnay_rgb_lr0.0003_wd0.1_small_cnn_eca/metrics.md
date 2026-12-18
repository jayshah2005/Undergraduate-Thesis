# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.548 ± 0.019 | 0.430 ± 0.105 | 0.661 ± 0.102 | 0.550 ± 0.033 | 0.476 ± 0.056 |
| CNN + ECA, mean pool | 0.534 ± 0.010 | 0.310 ± 0.085 | 0.747 ± 0.070 | 0.538 ± 0.013 | 0.387 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 52.4 | 69.6 | 43.4 | 84.6 |
| CNN + ECA, mean pool | 37.8 | 84.2 | 32.4 | 95.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.592 ± 0.030 | 0.509 ± 0.078 | 0.637 ± 0.076 | 0.435 ± 0.034 | 0.466 ± 0.032 |
| CNN + ECA, mean pool | 0.617 ± 0.016 | 0.480 ± 0.096 | 0.691 ± 0.060 | 0.457 ± 0.020 | 0.464 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 44.8 | 43.2 | 58.8 | 103.2 |
| CNN + ECA, mean pool | 42.2 | 45.8 | 50.0 | 112.0 |
