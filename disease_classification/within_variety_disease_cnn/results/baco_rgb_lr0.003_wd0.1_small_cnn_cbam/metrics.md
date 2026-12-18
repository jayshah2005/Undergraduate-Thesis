# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.546 ± 0.049 | 0.516 ± 0.132 | 0.569 ± 0.123 | 0.478 ± 0.054 | 0.490 ± 0.067 |
| CNN + CBAM, mean pool | 0.513 ± 0.063 | 0.460 ± 0.085 | 0.553 ± 0.123 | 0.443 ± 0.060 | 0.448 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 55.2 | 51.8 | 60.8 | 80.2 |
| CNN + CBAM, mean pool | 49.2 | 57.8 | 63.0 | 78.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.509 ± 0.018 | 0.361 ± 0.096 | 0.685 ± 0.107 | 0.583 ± 0.035 | 0.439 ± 0.069 |
| CNN + CBAM, mean pool | 0.501 ± 0.021 | 0.335 ± 0.095 | 0.699 ± 0.101 | 0.577 ± 0.044 | 0.415 ± 0.076 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48.8 | 86.2 | 35.6 | 77.4 |
| CNN + CBAM, mean pool | 45.2 | 89.8 | 34.0 | 79.0 |
