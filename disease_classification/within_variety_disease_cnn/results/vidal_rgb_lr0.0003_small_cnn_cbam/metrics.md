# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.550 ± 0.112 | 0.362 ± 0.178 | 0.571 ± 0.143 | 0.085 ± 0.021 | 0.136 ± 0.042 |
| CNN + CBAM, mean pool | 0.562 ± 0.117 | 0.292 ± 0.155 | 0.593 ± 0.145 | 0.074 ± 0.018 | 0.116 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.4 | 16.6 | 96.0 | 128.0 |
| CNN + CBAM, mean pool | 7.6 | 18.4 | 91.2 | 132.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.467 ± 0.041 | 0.378 ± 0.066 | 0.668 ± 0.070 | 0.719 ± 0.037 | 0.493 ± 0.059 |
| CNN + CBAM, mean pool | 0.476 ± 0.036 | 0.383 ± 0.045 | 0.686 ± 0.057 | 0.732 ± 0.041 | 0.502 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 65.4 | 107.6 | 25.6 | 51.4 |
| CNN + CBAM, mean pool | 66.2 | 106.8 | 24.2 | 52.8 |
