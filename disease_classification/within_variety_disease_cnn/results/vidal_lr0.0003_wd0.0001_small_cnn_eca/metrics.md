# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.457 ± 0.113 | 0.423 ± 0.144 | 0.461 ± 0.142 | 0.082 ± 0.009 | 0.137 ± 0.019 |
| CNN + ECA, mean pool | 0.523 ± 0.093 | 0.308 ± 0.112 | 0.548 ± 0.109 | 0.074 ± 0.018 | 0.118 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 11.0 | 15.0 | 120.8 | 103.2 |
| CNN + ECA, mean pool | 8.0 | 18.0 | 101.2 | 122.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.474 ± 0.049 | 0.451 ± 0.082 | 0.525 ± 0.093 | 0.680 ± 0.037 | 0.539 ± 0.066 |
| CNN + ECA, mean pool | 0.495 ± 0.041 | 0.476 ± 0.080 | 0.538 ± 0.052 | 0.697 ± 0.018 | 0.563 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 78.0 | 95.0 | 36.6 | 40.4 |
| CNN + ECA, mean pool | 82.4 | 90.6 | 35.6 | 41.4 |
