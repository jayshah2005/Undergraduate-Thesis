# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.558 ± 0.066 | 0.607 ± 0.126 | 0.521 ± 0.129 | 0.494 ± 0.056 | 0.539 ± 0.072 |
| CNN + CBAM, mean pool | 0.570 ± 0.013 | 0.617 ± 0.113 | 0.535 ± 0.092 | 0.502 ± 0.012 | 0.549 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 65.0 | 42.0 | 67.6 | 73.4 |
| CNN + CBAM, mean pool | 66.0 | 41.0 | 65.6 | 75.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.522 ± 0.019 | 0.593 ± 0.164 | 0.437 ± 0.194 | 0.561 ± 0.027 | 0.566 ± 0.067 |
| CNN + CBAM, mean pool | 0.537 ± 0.021 | 0.590 ± 0.110 | 0.474 ± 0.095 | 0.572 ± 0.013 | 0.577 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 80.0 | 55.0 | 63.6 | 49.4 |
| CNN + CBAM, mean pool | 79.6 | 55.4 | 59.4 | 53.6 |
