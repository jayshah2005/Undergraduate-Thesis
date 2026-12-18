# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.530 ± 0.059 | 0.632 ± 0.095 | 0.452 ± 0.147 | 0.472 ± 0.044 | 0.536 ± 0.039 |
| CNN + CBAM, mean pool | 0.551 ± 0.050 | 0.621 ± 0.172 | 0.498 ± 0.185 | 0.489 ± 0.034 | 0.536 ± 0.066 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 67.6 | 39.4 | 77.2 | 63.8 |
| CNN + CBAM, mean pool | 66.4 | 40.6 | 70.8 | 70.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.519 ± 0.028 | 0.505 ± 0.198 | 0.535 ± 0.180 | 0.564 ± 0.010 | 0.516 ± 0.121 |
| CNN + CBAM, mean pool | 0.498 ± 0.027 | 0.483 ± 0.100 | 0.515 ± 0.120 | 0.545 ± 0.034 | 0.507 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 68.2 | 66.8 | 52.6 | 60.4 |
| CNN + CBAM, mean pool | 65.2 | 69.8 | 54.8 | 58.2 |
