# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.544 ± 0.017 | 0.389 ± 0.060 | 0.692 ± 0.067 | 0.549 ± 0.031 | 0.452 ± 0.039 |
| CNN + ECA, mean pool | 0.562 ± 0.025 | 0.480 ± 0.077 | 0.639 ± 0.050 | 0.559 ± 0.029 | 0.515 ± 0.049 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 47.4 | 74.6 | 39.4 | 88.6 |
| CNN + ECA, mean pool | 58.6 | 63.4 | 46.2 | 81.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.634 ± 0.026 | 0.486 ± 0.138 | 0.715 ± 0.076 | 0.478 ± 0.043 | 0.476 ± 0.089 |
| CNN + ECA, mean pool | 0.636 ± 0.027 | 0.523 ± 0.080 | 0.698 ± 0.076 | 0.488 ± 0.029 | 0.501 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 42.8 | 45.2 | 46.2 | 115.8 |
| CNN + ECA, mean pool | 46.0 | 42.0 | 49.0 | 113.0 |
