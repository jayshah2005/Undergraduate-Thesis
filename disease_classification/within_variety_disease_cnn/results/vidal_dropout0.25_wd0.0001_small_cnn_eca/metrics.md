# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.425 ± 0.091 | 0.446 ± 0.111 | 0.422 ± 0.113 | 0.082 ± 0.007 | 0.137 ± 0.015 |
| CNN + ECA, mean pool | 0.462 ± 0.079 | 0.400 ± 0.120 | 0.469 ± 0.101 | 0.079 ± 0.012 | 0.132 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.6 | 14.4 | 129.4 | 94.6 |
| CNN + ECA, mean pool | 10.4 | 15.6 | 119.0 | 105.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.497 ± 0.032 | 0.474 ± 0.101 | 0.548 ± 0.123 | 0.706 ± 0.019 | 0.560 ± 0.078 |
| CNN + ECA, mean pool | 0.491 ± 0.021 | 0.443 ± 0.066 | 0.600 ± 0.102 | 0.716 ± 0.026 | 0.544 ± 0.044 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 82.0 | 91.0 | 34.8 | 42.2 |
| CNN + ECA, mean pool | 76.6 | 96.4 | 30.8 | 46.2 |
