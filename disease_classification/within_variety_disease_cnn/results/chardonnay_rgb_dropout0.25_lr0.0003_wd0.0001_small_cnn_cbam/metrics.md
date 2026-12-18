# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.511 ± 0.034 | 0.339 ± 0.153 | 0.675 ± 0.095 | 0.484 ± 0.057 | 0.389 ± 0.131 |
| CNN + CBAM, mean pool | 0.524 ± 0.028 | 0.359 ± 0.199 | 0.681 ± 0.177 | 0.511 ± 0.041 | 0.397 ± 0.159 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41.4 | 80.6 | 41.6 | 86.4 |
| CNN + CBAM, mean pool | 43.8 | 78.2 | 40.8 | 87.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.635 ± 0.020 | 0.436 ± 0.150 | 0.743 ± 0.105 | 0.484 ± 0.024 | 0.446 ± 0.081 |
| CNN + CBAM, mean pool | 0.617 ± 0.051 | 0.493 ± 0.106 | 0.684 ± 0.115 | 0.468 ± 0.055 | 0.472 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 38.4 | 49.6 | 41.6 | 120.4 |
| CNN + CBAM, mean pool | 43.4 | 44.6 | 51.2 | 110.8 |
