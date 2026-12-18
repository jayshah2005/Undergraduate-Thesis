# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.551 ± 0.013 | 0.610 ± 0.079 | 0.495 ± 0.093 | 0.537 ± 0.019 | 0.568 ± 0.031 |
| CNN + ECA, mean pool | 0.539 ± 0.017 | 0.569 ± 0.071 | 0.511 ± 0.084 | 0.527 ± 0.019 | 0.545 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 74.4 | 47.6 | 64.6 | 63.4 |
| CNN + ECA, mean pool | 69.4 | 52.6 | 62.6 | 65.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.605 ± 0.054 | 0.402 ± 0.087 | 0.715 ± 0.107 | 0.443 ± 0.069 | 0.415 ± 0.055 |
| CNN + ECA, mean pool | 0.515 ± 0.040 | 0.509 ± 0.072 | 0.519 ± 0.089 | 0.366 ± 0.023 | 0.424 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 35.4 | 52.6 | 46.2 | 115.8 |
| CNN + ECA, mean pool | 44.8 | 43.2 | 78.0 | 84.0 |
