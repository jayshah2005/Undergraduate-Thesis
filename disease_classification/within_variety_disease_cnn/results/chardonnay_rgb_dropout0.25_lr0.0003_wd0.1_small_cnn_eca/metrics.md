# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.546 ± 0.017 | 0.395 ± 0.138 | 0.689 ± 0.144 | 0.562 ± 0.047 | 0.446 ± 0.102 |
| CNN + ECA, mean pool | 0.537 ± 0.022 | 0.362 ± 0.076 | 0.703 ± 0.064 | 0.537 ± 0.037 | 0.429 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 48.2 | 73.8 | 39.8 | 88.2 |
| CNN + ECA, mean pool | 44.2 | 77.8 | 38.0 | 90.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.604 ± 0.025 | 0.495 ± 0.077 | 0.663 ± 0.066 | 0.446 ± 0.025 | 0.467 ± 0.034 |
| CNN + ECA, mean pool | 0.619 ± 0.014 | 0.493 ± 0.104 | 0.688 ± 0.070 | 0.462 ± 0.016 | 0.473 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 43.6 | 44.4 | 54.6 | 107.4 |
| CNN + ECA, mean pool | 43.4 | 44.6 | 50.6 | 111.4 |
