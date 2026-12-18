# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.577 ± 0.018 | 0.579 ± 0.120 | 0.575 ± 0.132 | 0.570 ± 0.033 | 0.567 ± 0.049 |
| CNN + ECA, mean pool | 0.553 ± 0.014 | 0.603 ± 0.069 | 0.505 ± 0.077 | 0.538 ± 0.016 | 0.567 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 70.6 | 51.4 | 54.4 | 73.6 |
| CNN + ECA, mean pool | 73.6 | 48.4 | 63.4 | 64.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.598 ± 0.038 | 0.434 ± 0.045 | 0.688 ± 0.071 | 0.435 ± 0.051 | 0.432 ± 0.029 |
| CNN + ECA, mean pool | 0.544 ± 0.047 | 0.534 ± 0.080 | 0.549 ± 0.094 | 0.394 ± 0.036 | 0.451 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 38.2 | 49.8 | 50.6 | 111.4 |
| CNN + ECA, mean pool | 47.0 | 41.0 | 73.0 | 89.0 |
