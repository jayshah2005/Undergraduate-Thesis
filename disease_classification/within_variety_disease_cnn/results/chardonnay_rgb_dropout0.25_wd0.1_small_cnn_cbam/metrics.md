# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.528 ± 0.039 | 0.308 ± 0.155 | 0.738 ± 0.097 | 0.510 ± 0.085 | 0.373 ± 0.141 |
| CNN + CBAM, mean pool | 0.549 ± 0.023 | 0.443 ± 0.086 | 0.650 ± 0.105 | 0.551 ± 0.036 | 0.486 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 37.6 | 84.4 | 33.6 | 94.4 |
| CNN + CBAM, mean pool | 54.0 | 68.0 | 44.8 | 83.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.625 ± 0.012 | 0.459 ± 0.119 | 0.715 ± 0.050 | 0.463 ± 0.024 | 0.457 ± 0.073 |
| CNN + CBAM, mean pool | 0.606 ± 0.047 | 0.420 ± 0.182 | 0.707 ± 0.136 | 0.444 ± 0.048 | 0.413 ± 0.109 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 40.4 | 47.6 | 46.2 | 115.8 |
| CNN + CBAM, mean pool | 37.0 | 51.0 | 47.4 | 114.6 |
