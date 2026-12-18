# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.542 ± 0.038 | 0.530 ± 0.066 | 0.555 ± 0.121 | 0.537 ± 0.042 | 0.529 ± 0.027 |
| CNN + CBAM, mean pool | 0.537 ± 0.032 | 0.513 ± 0.072 | 0.559 ± 0.120 | 0.532 ± 0.037 | 0.518 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 64.6 | 57.4 | 57.0 | 71.0 |
| CNN + CBAM, mean pool | 62.6 | 59.4 | 56.4 | 71.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.526 ± 0.055 | 0.568 ± 0.083 | 0.502 ± 0.125 | 0.387 ± 0.028 | 0.456 ± 0.023 |
| CNN + CBAM, mean pool | 0.532 ± 0.030 | 0.509 ± 0.098 | 0.544 ± 0.086 | 0.378 ± 0.020 | 0.430 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 50.0 | 38.0 | 80.6 | 81.4 |
| CNN + CBAM, mean pool | 44.8 | 43.2 | 73.8 | 88.2 |
