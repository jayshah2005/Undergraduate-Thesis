# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.526 ± 0.017 | 0.518 ± 0.082 | 0.533 ± 0.093 | 0.515 ± 0.018 | 0.514 ± 0.036 |
| CNN + CBAM, mean pool | 0.526 ± 0.019 | 0.536 ± 0.137 | 0.516 ± 0.138 | 0.516 ± 0.021 | 0.517 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 63.2 | 58.8 | 59.8 | 68.2 |
| CNN + CBAM, mean pool | 65.4 | 56.6 | 62.0 | 66.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.633 ± 0.067 | 0.445 ± 0.087 | 0.735 ± 0.148 | 0.502 ± 0.085 | 0.460 ± 0.019 |
| CNN + CBAM, mean pool | 0.626 ± 0.042 | 0.491 ± 0.044 | 0.700 ± 0.074 | 0.476 ± 0.052 | 0.481 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 39.2 | 48.8 | 43.0 | 119.0 |
| CNN + CBAM, mean pool | 43.2 | 44.8 | 48.6 | 113.4 |
