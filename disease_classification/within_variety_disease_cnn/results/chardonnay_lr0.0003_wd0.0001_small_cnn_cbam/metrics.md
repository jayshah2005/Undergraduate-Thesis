# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.562 ± 0.026 | 0.538 ± 0.112 | 0.584 ± 0.082 | 0.552 ± 0.028 | 0.540 ± 0.062 |
| CNN + CBAM, mean pool | 0.508 ± 0.034 | 0.461 ± 0.095 | 0.553 ± 0.103 | 0.496 ± 0.042 | 0.474 ± 0.060 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 65.6 | 56.4 | 53.2 | 74.8 |
| CNN + CBAM, mean pool | 56.2 | 65.8 | 57.2 | 70.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.546 ± 0.069 | 0.548 ± 0.064 | 0.546 ± 0.135 | 0.405 ± 0.060 | 0.461 ± 0.025 |
| CNN + CBAM, mean pool | 0.550 ± 0.046 | 0.525 ± 0.044 | 0.564 ± 0.072 | 0.398 ± 0.043 | 0.452 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48.2 | 39.8 | 73.6 | 88.4 |
| CNN + CBAM, mean pool | 46.2 | 41.8 | 70.6 | 91.4 |
