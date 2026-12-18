# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.477 ± 0.086 | 0.431 ± 0.117 | 0.482 ± 0.109 | 0.087 ± 0.008 | 0.144 ± 0.018 |
| CNN + CBAM, mean pool | 0.526 ± 0.096 | 0.369 ± 0.058 | 0.544 ± 0.112 | 0.088 ± 0.012 | 0.141 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 11.2 | 14.8 | 116.0 | 108.0 |
| CNN + CBAM, mean pool | 9.6 | 16.4 | 102.2 | 121.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.512 ± 0.054 | 0.482 ± 0.103 | 0.579 ± 0.092 | 0.720 ± 0.034 | 0.573 ± 0.076 |
| CNN + CBAM, mean pool | 0.500 ± 0.024 | 0.474 ± 0.058 | 0.558 ± 0.080 | 0.708 ± 0.024 | 0.566 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 83.4 | 89.6 | 32.4 | 44.6 |
| CNN + CBAM, mean pool | 82.0 | 91.0 | 34.0 | 43.0 |
