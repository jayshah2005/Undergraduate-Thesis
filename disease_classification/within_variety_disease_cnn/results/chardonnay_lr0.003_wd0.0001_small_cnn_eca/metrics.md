# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.534 ± 0.026 | 0.561 ± 0.084 | 0.509 ± 0.124 | 0.525 ± 0.027 | 0.538 ± 0.027 |
| CNN + ECA, mean pool | 0.538 ± 0.015 | 0.597 ± 0.096 | 0.481 ± 0.112 | 0.525 ± 0.020 | 0.555 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 68.4 | 53.6 | 62.8 | 65.2 |
| CNN + ECA, mean pool | 72.8 | 49.2 | 66.4 | 61.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.598 ± 0.088 | 0.473 ± 0.071 | 0.665 ± 0.156 | 0.453 ± 0.080 | 0.455 ± 0.045 |
| CNN + ECA, mean pool | 0.557 ± 0.052 | 0.466 ± 0.073 | 0.606 ± 0.111 | 0.399 ± 0.055 | 0.425 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 41.6 | 46.4 | 54.2 | 107.8 |
| CNN + ECA, mean pool | 41.0 | 47.0 | 63.8 | 98.2 |
