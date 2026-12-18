# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.539 ± 0.034 | 0.438 ± 0.081 | 0.636 ± 0.131 | 0.542 ± 0.041 | 0.478 ± 0.039 |
| CNN + CBAM, mean pool | 0.552 ± 0.007 | 0.502 ± 0.040 | 0.600 ± 0.044 | 0.545 ± 0.010 | 0.522 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.4 | 68.6 | 46.6 | 81.4 |
| CNN + CBAM, mean pool | 61.2 | 60.8 | 51.2 | 76.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.623 ± 0.021 | 0.468 ± 0.055 | 0.707 ± 0.017 | 0.464 ± 0.033 | 0.466 ± 0.043 |
| CNN + CBAM, mean pool | 0.611 ± 0.013 | 0.430 ± 0.110 | 0.710 ± 0.067 | 0.445 ± 0.019 | 0.432 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41.2 | 46.8 | 47.4 | 114.6 |
| CNN + CBAM, mean pool | 37.8 | 50.2 | 47.0 | 115.0 |
