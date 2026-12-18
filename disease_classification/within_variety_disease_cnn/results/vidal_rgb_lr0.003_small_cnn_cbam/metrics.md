# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.509 ± 0.123 | 0.369 ± 0.140 | 0.525 ± 0.150 | 0.082 ± 0.017 | 0.132 ± 0.032 |
| CNN + CBAM, mean pool | 0.518 ± 0.173 | 0.354 ± 0.162 | 0.537 ± 0.210 | 0.083 ± 0.023 | 0.131 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.6 | 16.4 | 106.4 | 117.6 |
| CNN + CBAM, mean pool | 9.2 | 16.8 | 103.8 | 120.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.498 ± 0.047 | 0.436 ± 0.093 | 0.639 ± 0.089 | 0.731 ± 0.032 | 0.542 ± 0.073 |
| CNN + CBAM, mean pool | 0.498 ± 0.049 | 0.466 ± 0.100 | 0.571 ± 0.069 | 0.708 ± 0.016 | 0.558 ± 0.077 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 75.4 | 97.6 | 27.8 | 49.2 |
| CNN + CBAM, mean pool | 80.6 | 92.4 | 33.0 | 44.0 |
