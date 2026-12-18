# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.557 ± 0.067 | 0.527 ± 0.180 | 0.580 ± 0.169 | 0.489 ± 0.067 | 0.494 ± 0.118 |
| CNN + CBAM, mean pool | 0.573 ± 0.004 | 0.587 ± 0.155 | 0.563 ± 0.123 | 0.506 ± 0.008 | 0.535 ± 0.070 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 56.4 | 50.6 | 59.2 | 81.8 |
| CNN + CBAM, mean pool | 62.8 | 44.2 | 61.6 | 79.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.486 ± 0.027 | 0.449 ± 0.105 | 0.531 ± 0.101 | 0.531 ± 0.032 | 0.482 ± 0.077 |
| CNN + CBAM, mean pool | 0.509 ± 0.016 | 0.578 ± 0.087 | 0.427 ± 0.108 | 0.547 ± 0.017 | 0.559 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 60.6 | 74.4 | 53.0 | 60.0 |
| CNN + CBAM, mean pool | 78.0 | 57.0 | 64.8 | 48.2 |
