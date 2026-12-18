# Disease CNN: CNN + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.640 ± 0.077 | 0.269 ± 0.125 | 0.683 ± 0.095 | 0.089 ± 0.031 | 0.132 ± 0.047 |
| CNN + ECA, mean pool | 0.537 ± 0.093 | 0.392 ± 0.117 | 0.554 ± 0.114 | 0.092 ± 0.015 | 0.148 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 7.0 | 19.0 | 71.0 | 153.0 |
| CNN + ECA, mean pool | 10.2 | 15.8 | 100.0 | 124.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.468 ± 0.035 | 0.383 ± 0.050 | 0.660 ± 0.089 | 0.718 ± 0.048 | 0.498 ± 0.046 |
| CNN + ECA, mean pool | 0.462 ± 0.014 | 0.390 ± 0.043 | 0.623 ± 0.060 | 0.700 ± 0.014 | 0.499 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 66.2 | 106.8 | 26.2 | 50.8 |
| CNN + ECA, mean pool | 67.4 | 105.6 | 29.0 | 48.0 |
