# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.549 ± 0.033 | 0.402 ± 0.153 | 0.689 ± 0.129 | 0.550 ± 0.063 | 0.452 ± 0.113 |
| CNN + CBAM, mean pool | 0.520 ± 0.027 | 0.387 ± 0.117 | 0.647 ± 0.101 | 0.509 ± 0.042 | 0.433 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 49.0 | 73.0 | 39.8 | 88.2 |
| CNN + CBAM, mean pool | 47.2 | 74.8 | 45.2 | 82.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.608 ± 0.031 | 0.450 ± 0.122 | 0.694 ± 0.073 | 0.443 ± 0.047 | 0.442 ± 0.068 |
| CNN + CBAM, mean pool | 0.624 ± 0.030 | 0.427 ± 0.128 | 0.731 ± 0.081 | 0.463 ± 0.050 | 0.438 ± 0.073 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 39.6 | 48.4 | 49.6 | 112.4 |
| CNN + CBAM, mean pool | 37.6 | 50.4 | 43.6 | 118.4 |
