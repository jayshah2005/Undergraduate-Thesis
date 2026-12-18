# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.515 ± 0.019 | 0.525 ± 0.163 | 0.506 ± 0.123 | 0.497 ± 0.029 | 0.502 ± 0.105 |
| CNN, mean pool | 0.552 ± 0.014 | 0.544 ± 0.077 | 0.559 ± 0.059 | 0.540 ± 0.014 | 0.540 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 64.0 | 58.0 | 63.2 | 64.8 |
| CNN, mean pool | 66.4 | 55.6 | 56.4 | 71.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.561 ± 0.067 | 0.416 ± 0.124 | 0.640 ± 0.168 | 0.400 ± 0.048 | 0.394 ± 0.043 |
| CNN, mean pool | 0.598 ± 0.050 | 0.391 ± 0.087 | 0.710 ± 0.092 | 0.428 ± 0.069 | 0.404 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 36.6 | 51.4 | 58.4 | 103.6 |
| CNN, mean pool | 34.4 | 53.6 | 47.0 | 115.0 |
