# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.559 ± 0.029 | 0.552 ± 0.069 | 0.566 ± 0.116 | 0.553 ± 0.032 | 0.549 ± 0.021 |
| CNN + ECA, mean pool | 0.551 ± 0.020 | 0.621 ± 0.073 | 0.484 ± 0.099 | 0.537 ± 0.023 | 0.573 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 67.4 | 54.6 | 55.6 | 72.4 |
| CNN + ECA, mean pool | 75.8 | 46.2 | 66.0 | 62.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.537 ± 0.076 | 0.480 ± 0.113 | 0.568 ± 0.160 | 0.386 ± 0.057 | 0.419 ± 0.047 |
| CNN + ECA, mean pool | 0.560 ± 0.078 | 0.532 ± 0.097 | 0.575 ± 0.168 | 0.422 ± 0.071 | 0.459 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 42.2 | 45.8 | 70.0 | 92.0 |
| CNN + ECA, mean pool | 46.8 | 41.2 | 68.8 | 93.2 |
