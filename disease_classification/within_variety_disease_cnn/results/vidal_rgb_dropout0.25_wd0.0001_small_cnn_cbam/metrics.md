# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.562 ± 0.177 | 0.369 ± 0.255 | 0.585 ± 0.225 | 0.082 ± 0.032 | 0.130 ± 0.064 |
| CNN + CBAM, mean pool | 0.507 ± 0.228 | 0.454 ± 0.233 | 0.513 ± 0.278 | 0.115 ± 0.051 | 0.164 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.6 | 16.4 | 93.0 | 131.0 |
| CNN + CBAM, mean pool | 11.8 | 14.2 | 109.0 | 115.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.480 ± 0.041 | 0.384 ± 0.070 | 0.696 ± 0.090 | 0.741 ± 0.044 | 0.502 ± 0.067 |
| CNN + CBAM, mean pool | 0.470 ± 0.040 | 0.390 ± 0.042 | 0.649 ± 0.038 | 0.712 ± 0.042 | 0.503 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 66.4 | 106.6 | 23.4 | 53.6 |
| CNN + CBAM, mean pool | 67.4 | 105.6 | 27.0 | 50.0 |
