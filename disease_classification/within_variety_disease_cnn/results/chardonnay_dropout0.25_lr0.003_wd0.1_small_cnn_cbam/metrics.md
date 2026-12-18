# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.532 ± 0.057 | 0.515 ± 0.066 | 0.548 ± 0.144 | 0.529 ± 0.060 | 0.517 ± 0.035 |
| CNN + CBAM, mean pool | 0.544 ± 0.015 | 0.543 ± 0.073 | 0.545 ± 0.052 | 0.532 ± 0.014 | 0.535 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 62.8 | 59.2 | 57.8 | 70.2 |
| CNN + CBAM, mean pool | 66.2 | 55.8 | 58.2 | 69.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.578 ± 0.040 | 0.466 ± 0.090 | 0.640 ± 0.099 | 0.416 ± 0.037 | 0.435 ± 0.039 |
| CNN + CBAM, mean pool | 0.523 ± 0.086 | 0.552 ± 0.091 | 0.507 ± 0.165 | 0.389 ± 0.065 | 0.450 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41.0 | 47.0 | 58.4 | 103.6 |
| CNN + CBAM, mean pool | 48.6 | 39.4 | 79.8 | 82.2 |
