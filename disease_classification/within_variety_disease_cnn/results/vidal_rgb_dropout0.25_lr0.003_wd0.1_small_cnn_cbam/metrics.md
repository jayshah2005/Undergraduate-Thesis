# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.406 ± 0.107 | 0.454 ± 0.160 | 0.401 ± 0.133 | 0.080 ± 0.021 | 0.135 ± 0.036 |
| CNN + CBAM, mean pool | 0.527 ± 0.182 | 0.377 ± 0.233 | 0.545 ± 0.230 | 0.083 ± 0.016 | 0.132 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.8 | 14.2 | 134.2 | 89.8 |
| CNN + CBAM, mean pool | 9.8 | 16.2 | 102.0 | 122.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.514 ± 0.045 | 0.472 ± 0.074 | 0.608 ± 0.040 | 0.728 ± 0.026 | 0.571 ± 0.060 |
| CNN + CBAM, mean pool | 0.507 ± 0.036 | 0.438 ± 0.069 | 0.662 ± 0.098 | 0.747 ± 0.041 | 0.549 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 81.6 | 91.4 | 30.2 | 46.8 |
| CNN + CBAM, mean pool | 75.8 | 97.2 | 26.0 | 51.0 |
