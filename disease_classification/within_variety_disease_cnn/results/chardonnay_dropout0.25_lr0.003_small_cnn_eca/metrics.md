# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.535 ± 0.015 | 0.574 ± 0.128 | 0.498 ± 0.113 | 0.521 ± 0.015 | 0.541 ± 0.057 |
| CNN + ECA, mean pool | 0.546 ± 0.035 | 0.561 ± 0.047 | 0.533 ± 0.081 | 0.536 ± 0.036 | 0.547 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 70.0 | 52.0 | 64.2 | 63.8 |
| CNN + ECA, mean pool | 68.4 | 53.6 | 59.8 | 68.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.578 ± 0.079 | 0.455 ± 0.111 | 0.646 ± 0.161 | 0.423 ± 0.067 | 0.429 ± 0.059 |
| CNN + ECA, mean pool | 0.629 ± 0.027 | 0.434 ± 0.111 | 0.735 ± 0.074 | 0.473 ± 0.039 | 0.446 ± 0.064 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 40.0 | 48.0 | 57.4 | 104.6 |
| CNN + ECA, mean pool | 38.2 | 49.8 | 43.0 | 119.0 |
