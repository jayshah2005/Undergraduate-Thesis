# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.545 ± 0.021 | 0.559 ± 0.082 | 0.531 ± 0.090 | 0.534 ± 0.024 | 0.543 ± 0.035 |
| CNN + CBAM, mean pool | 0.547 ± 0.022 | 0.541 ± 0.088 | 0.553 ± 0.096 | 0.537 ± 0.024 | 0.536 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 68.2 | 53.8 | 60.0 | 68.0 |
| CNN + CBAM, mean pool | 66.0 | 56.0 | 57.2 | 70.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.554 ± 0.074 | 0.473 ± 0.106 | 0.599 ± 0.160 | 0.404 ± 0.066 | 0.425 ± 0.042 |
| CNN + CBAM, mean pool | 0.605 ± 0.039 | 0.491 ± 0.096 | 0.667 ± 0.101 | 0.451 ± 0.050 | 0.464 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41.6 | 46.4 | 65.0 | 97.0 |
| CNN + CBAM, mean pool | 43.2 | 44.8 | 54.0 | 108.0 |
