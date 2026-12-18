# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.526 ± 0.159 | 0.415 ± 0.074 | 0.539 ± 0.185 | 0.102 ± 0.026 | 0.160 ± 0.031 |
| CNN + CBAM, mean pool | 0.594 ± 0.176 | 0.323 ± 0.205 | 0.626 ± 0.219 | 0.085 ± 0.027 | 0.129 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 10.8 | 15.2 | 103.2 | 120.8 |
| CNN + CBAM, mean pool | 8.4 | 17.6 | 83.8 | 140.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.458 ± 0.008 | 0.371 ± 0.026 | 0.655 ± 0.062 | 0.709 ± 0.023 | 0.486 ± 0.019 |
| CNN + CBAM, mean pool | 0.494 ± 0.046 | 0.431 ± 0.063 | 0.636 ± 0.053 | 0.726 ± 0.039 | 0.540 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 64.2 | 108.8 | 26.6 | 50.4 |
| CNN + CBAM, mean pool | 74.6 | 98.4 | 28.0 | 49.0 |
