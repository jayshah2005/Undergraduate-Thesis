# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.506 ± 0.045 | 0.302 ± 0.146 | 0.702 ± 0.099 | 0.477 ± 0.074 | 0.359 ± 0.130 |
| CNN + CBAM, mean pool | 0.503 ± 0.035 | 0.380 ± 0.214 | 0.620 ± 0.212 | 0.481 ± 0.049 | 0.400 ± 0.153 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 36.8 | 85.2 | 38.2 | 89.8 |
| CNN + CBAM, mean pool | 46.4 | 75.6 | 48.6 | 79.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.626 ± 0.022 | 0.448 ± 0.101 | 0.722 ± 0.051 | 0.465 ± 0.032 | 0.453 ± 0.062 |
| CNN + CBAM, mean pool | 0.626 ± 0.015 | 0.448 ± 0.111 | 0.723 ± 0.078 | 0.470 ± 0.017 | 0.452 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 39.4 | 48.6 | 45.0 | 117.0 |
| CNN + CBAM, mean pool | 39.4 | 48.6 | 44.8 | 117.2 |
