# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.543 ± 0.015 | 0.602 ± 0.082 | 0.487 ± 0.105 | 0.531 ± 0.023 | 0.560 ± 0.030 |
| CNN + ECA, mean pool | 0.534 ± 0.024 | 0.549 ± 0.065 | 0.520 ± 0.079 | 0.523 ± 0.024 | 0.534 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 73.4 | 48.6 | 65.6 | 62.4 |
| CNN + ECA, mean pool | 67.0 | 55.0 | 61.4 | 66.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.582 ± 0.043 | 0.389 ± 0.058 | 0.686 ± 0.087 | 0.409 ± 0.049 | 0.395 ± 0.031 |
| CNN + ECA, mean pool | 0.535 ± 0.065 | 0.461 ± 0.044 | 0.575 ± 0.114 | 0.378 ± 0.054 | 0.413 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 34.2 | 53.8 | 50.8 | 111.2 |
| CNN + ECA, mean pool | 40.6 | 47.4 | 68.8 | 93.2 |
