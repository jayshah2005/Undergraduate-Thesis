# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.514 ± 0.034 | 0.364 ± 0.151 | 0.656 ± 0.106 | 0.493 ± 0.045 | 0.408 ± 0.121 |
| CNN + CBAM, mean pool | 0.521 ± 0.029 | 0.356 ± 0.178 | 0.678 ± 0.170 | 0.513 ± 0.061 | 0.399 ± 0.134 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 44.4 | 77.6 | 44.0 | 84.0 |
| CNN + CBAM, mean pool | 43.4 | 78.6 | 41.2 | 86.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.641 ± 0.018 | 0.434 ± 0.126 | 0.753 ± 0.083 | 0.491 ± 0.022 | 0.452 ± 0.068 |
| CNN + CBAM, mean pool | 0.615 ± 0.054 | 0.464 ± 0.072 | 0.698 ± 0.105 | 0.464 ± 0.059 | 0.459 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 38.2 | 49.8 | 40.0 | 122.0 |
| CNN + CBAM, mean pool | 40.8 | 47.2 | 49.0 | 113.0 |
