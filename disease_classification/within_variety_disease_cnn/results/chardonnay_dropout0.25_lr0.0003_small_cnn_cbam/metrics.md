# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.546 ± 0.017 | 0.525 ± 0.101 | 0.566 ± 0.082 | 0.535 ± 0.015 | 0.526 ± 0.050 |
| CNN + CBAM, mean pool | 0.541 ± 0.025 | 0.464 ± 0.133 | 0.614 ± 0.148 | 0.540 ± 0.038 | 0.488 ± 0.075 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 64.0 | 58.0 | 55.6 | 72.4 |
| CNN + CBAM, mean pool | 56.6 | 65.4 | 49.4 | 78.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.558 ± 0.028 | 0.534 ± 0.055 | 0.570 ± 0.030 | 0.403 ± 0.032 | 0.459 ± 0.040 |
| CNN + CBAM, mean pool | 0.542 ± 0.077 | 0.582 ± 0.087 | 0.520 ± 0.159 | 0.408 ± 0.062 | 0.473 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 47.0 | 41.0 | 69.6 | 92.4 |
| CNN + CBAM, mean pool | 51.2 | 36.8 | 77.8 | 84.2 |
