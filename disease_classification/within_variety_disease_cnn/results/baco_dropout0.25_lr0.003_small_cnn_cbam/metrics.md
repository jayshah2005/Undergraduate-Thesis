# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.573 ± 0.016 | 0.540 ± 0.102 | 0.597 ± 0.062 | 0.503 ± 0.015 | 0.518 ± 0.050 |
| CNN + CBAM, mean pool | 0.544 ± 0.047 | 0.510 ± 0.103 | 0.569 ± 0.132 | 0.478 ± 0.046 | 0.488 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 57.8 | 49.2 | 56.8 | 84.2 |
| CNN + CBAM, mean pool | 54.6 | 52.4 | 60.8 | 80.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.506 ± 0.021 | 0.427 ± 0.156 | 0.602 ± 0.148 | 0.561 ± 0.013 | 0.471 ± 0.110 |
| CNN + CBAM, mean pool | 0.502 ± 0.031 | 0.471 ± 0.056 | 0.540 ± 0.040 | 0.549 ± 0.030 | 0.506 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 57.6 | 77.4 | 45.0 | 68.0 |
| CNN + CBAM, mean pool | 63.6 | 71.4 | 52.0 | 61.0 |
