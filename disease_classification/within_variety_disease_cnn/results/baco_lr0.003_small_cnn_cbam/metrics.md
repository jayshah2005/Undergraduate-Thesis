# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.558 ± 0.063 | 0.507 ± 0.153 | 0.597 ± 0.206 | 0.506 ± 0.060 | 0.489 ± 0.067 |
| CNN + CBAM, mean pool | 0.524 ± 0.052 | 0.692 ± 0.131 | 0.397 ± 0.177 | 0.471 ± 0.033 | 0.553 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 54.2 | 52.8 | 56.8 | 84.2 |
| CNN + CBAM, mean pool | 74.0 | 33.0 | 85.0 | 56.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.514 ± 0.023 | 0.513 ± 0.122 | 0.515 ± 0.121 | 0.558 ± 0.016 | 0.529 ± 0.067 |
| CNN + CBAM, mean pool | 0.481 ± 0.030 | 0.498 ± 0.212 | 0.462 ± 0.195 | 0.522 ± 0.018 | 0.496 ± 0.099 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 69.2 | 65.8 | 54.8 | 58.2 |
| CNN + CBAM, mean pool | 67.2 | 67.8 | 60.8 | 52.2 |
