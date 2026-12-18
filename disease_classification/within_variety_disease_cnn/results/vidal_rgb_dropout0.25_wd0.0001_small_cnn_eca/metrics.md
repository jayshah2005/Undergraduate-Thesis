# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.576 ± 0.076 | 0.369 ± 0.080 | 0.600 ± 0.092 | 0.098 ± 0.010 | 0.153 ± 0.015 |
| CNN + ECA, mean pool | 0.530 ± 0.079 | 0.408 ± 0.197 | 0.545 ± 0.107 | 0.091 ± 0.026 | 0.148 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9.6 | 16.4 | 89.6 | 134.4 |
| CNN + ECA, mean pool | 10.6 | 15.4 | 102.0 | 122.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.463 ± 0.038 | 0.390 ± 0.079 | 0.629 ± 0.057 | 0.701 ± 0.015 | 0.498 ± 0.065 |
| CNN + ECA, mean pool | 0.454 ± 0.019 | 0.361 ± 0.044 | 0.662 ± 0.041 | 0.706 ± 0.009 | 0.476 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 67.4 | 105.6 | 28.6 | 48.4 |
| CNN + ECA, mean pool | 62.4 | 110.6 | 26.0 | 51.0 |
