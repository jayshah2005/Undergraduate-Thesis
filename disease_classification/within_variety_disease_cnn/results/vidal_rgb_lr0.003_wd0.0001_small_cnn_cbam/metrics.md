# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.645 ± 0.080 | 0.300 ± 0.100 | 0.685 ± 0.096 | 0.101 ± 0.030 | 0.149 ± 0.042 |
| CNN + CBAM, mean pool | 0.531 ± 0.141 | 0.385 ± 0.184 | 0.548 ± 0.174 | 0.089 ± 0.020 | 0.141 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 7.8 | 18.2 | 70.6 | 153.4 |
| CNN + CBAM, mean pool | 10.0 | 16.0 | 101.2 | 122.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.484 ± 0.020 | 0.431 ± 0.035 | 0.603 ± 0.051 | 0.709 ± 0.023 | 0.536 ± 0.029 |
| CNN + CBAM, mean pool | 0.502 ± 0.039 | 0.457 ± 0.068 | 0.605 ± 0.093 | 0.724 ± 0.040 | 0.557 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 74.6 | 98.4 | 30.6 | 46.4 |
| CNN + CBAM, mean pool | 79.0 | 94.0 | 30.4 | 46.6 |
