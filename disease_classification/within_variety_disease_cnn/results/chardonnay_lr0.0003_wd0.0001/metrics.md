# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.522 ± 0.037 | 0.539 ± 0.168 | 0.505 ± 0.137 | 0.504 ± 0.045 | 0.512 ± 0.111 |
| CNN, mean pool | 0.549 ± 0.017 | 0.566 ± 0.068 | 0.533 ± 0.057 | 0.536 ± 0.016 | 0.549 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 65.8 | 56.2 | 63.4 | 64.6 |
| CNN, mean pool | 69.0 | 53.0 | 59.8 | 68.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.569 ± 0.071 | 0.377 ± 0.110 | 0.673 ± 0.165 | 0.403 ± 0.060 | 0.377 ± 0.033 |
| CNN, mean pool | 0.599 ± 0.048 | 0.398 ± 0.053 | 0.709 ± 0.080 | 0.434 ± 0.076 | 0.412 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 33.2 | 54.8 | 53.0 | 109.0 |
| CNN, mean pool | 35.0 | 53.0 | 47.2 | 114.8 |
