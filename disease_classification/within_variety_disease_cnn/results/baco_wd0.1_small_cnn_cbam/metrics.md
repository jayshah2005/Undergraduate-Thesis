# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.560 ± 0.073 | 0.527 ± 0.234 | 0.586 ± 0.228 | 0.492 ± 0.077 | 0.486 ± 0.150 |
| CNN + CBAM, mean pool | 0.555 ± 0.049 | 0.682 ± 0.113 | 0.458 ± 0.140 | 0.492 ± 0.033 | 0.567 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 56.4 | 50.6 | 58.4 | 82.6 |
| CNN + CBAM, mean pool | 73.0 | 34.0 | 76.4 | 64.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.515 ± 0.018 | 0.499 ± 0.090 | 0.535 ± 0.095 | 0.563 ± 0.020 | 0.525 ± 0.050 |
| CNN + CBAM, mean pool | 0.523 ± 0.022 | 0.542 ± 0.211 | 0.499 ± 0.208 | 0.567 ± 0.012 | 0.535 ± 0.114 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 67.4 | 67.6 | 52.6 | 60.4 |
| CNN + CBAM, mean pool | 73.2 | 61.8 | 56.6 | 56.4 |
