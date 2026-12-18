# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.490 ± 0.095 | 0.477 ± 0.167 | 0.491 ± 0.123 | 0.096 ± 0.019 | 0.158 ± 0.036 |
| CNN + CBAM, mean pool | 0.522 ± 0.117 | 0.331 ± 0.100 | 0.544 ± 0.136 | 0.080 ± 0.019 | 0.127 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 12.4 | 13.6 | 114.0 | 110.0 |
| CNN + CBAM, mean pool | 8.6 | 17.4 | 102.2 | 121.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.461 ± 0.027 | 0.354 ± 0.066 | 0.701 ± 0.084 | 0.731 ± 0.035 | 0.473 ± 0.061 |
| CNN + CBAM, mean pool | 0.481 ± 0.038 | 0.391 ± 0.043 | 0.683 ± 0.050 | 0.734 ± 0.041 | 0.509 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 61.2 | 111.8 | 23.0 | 54.0 |
| CNN + CBAM, mean pool | 67.6 | 105.4 | 24.4 | 52.6 |
