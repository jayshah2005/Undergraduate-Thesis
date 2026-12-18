# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.532 ± 0.054 | 0.555 ± 0.099 | 0.515 ± 0.130 | 0.469 ± 0.046 | 0.504 ± 0.047 |
| CNN + ECA, mean pool | 0.561 ± 0.022 | 0.579 ± 0.119 | 0.548 ± 0.059 | 0.490 ± 0.025 | 0.528 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 59.4 | 47.6 | 68.4 | 72.6 |
| CNN + ECA, mean pool | 62.0 | 45.0 | 63.8 | 77.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.501 ± 0.015 | 0.507 ± 0.168 | 0.494 ± 0.179 | 0.547 ± 0.016 | 0.512 ± 0.102 |
| CNN + ECA, mean pool | 0.506 ± 0.034 | 0.391 ± 0.036 | 0.644 ± 0.079 | 0.571 ± 0.054 | 0.463 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 68.4 | 66.6 | 57.2 | 55.8 |
| CNN + ECA, mean pool | 52.8 | 82.2 | 40.2 | 72.8 |
