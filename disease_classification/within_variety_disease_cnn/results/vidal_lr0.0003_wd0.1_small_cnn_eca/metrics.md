# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.457 ± 0.108 | 0.415 ± 0.126 | 0.462 ± 0.133 | 0.082 ± 0.011 | 0.136 ± 0.021 |
| CNN + ECA, mean pool | 0.499 ± 0.145 | 0.408 ± 0.171 | 0.510 ± 0.180 | 0.086 ± 0.016 | 0.140 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 10.8 | 15.2 | 120.6 | 103.4 |
| CNN + ECA, mean pool | 10.6 | 15.4 | 109.8 | 114.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.469 ± 0.052 | 0.427 ± 0.071 | 0.564 ± 0.043 | 0.685 ± 0.039 | 0.524 ± 0.064 |
| CNN + ECA, mean pool | 0.494 ± 0.034 | 0.474 ± 0.068 | 0.538 ± 0.052 | 0.696 ± 0.016 | 0.562 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 73.8 | 99.2 | 33.6 | 43.4 |
| CNN + ECA, mean pool | 82.0 | 91.0 | 35.6 | 41.4 |
