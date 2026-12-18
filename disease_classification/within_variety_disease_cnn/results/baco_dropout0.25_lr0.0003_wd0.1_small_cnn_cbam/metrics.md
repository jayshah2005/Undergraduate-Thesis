# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.563 ± 0.065 | 0.619 ± 0.112 | 0.521 ± 0.064 | 0.493 ± 0.064 | 0.548 ± 0.080 |
| CNN + CBAM, mean pool | 0.581 ± 0.021 | 0.581 ± 0.111 | 0.582 ± 0.075 | 0.513 ± 0.023 | 0.541 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 66.2 | 40.8 | 67.6 | 73.4 |
| CNN + CBAM, mean pool | 62.2 | 44.8 | 59.0 | 82.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.502 ± 0.027 | 0.578 ± 0.082 | 0.412 ± 0.101 | 0.541 ± 0.025 | 0.556 ± 0.038 |
| CNN + CBAM, mean pool | 0.507 ± 0.019 | 0.616 ± 0.036 | 0.377 ± 0.057 | 0.542 ± 0.016 | 0.576 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 78.0 | 57.0 | 66.4 | 46.6 |
| CNN + CBAM, mean pool | 83.2 | 51.8 | 70.4 | 42.6 |
