# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.542 ± 0.028 | 0.584 ± 0.073 | 0.502 ± 0.118 | 0.532 ± 0.033 | 0.553 ± 0.021 |
| CNN + ECA, mean pool | 0.528 ± 0.022 | 0.608 ± 0.086 | 0.452 ± 0.113 | 0.517 ± 0.026 | 0.555 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 71.2 | 50.8 | 63.8 | 64.2 |
| CNN + ECA, mean pool | 74.2 | 47.8 | 70.2 | 57.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.610 ± 0.063 | 0.468 ± 0.073 | 0.686 ± 0.128 | 0.465 ± 0.080 | 0.458 ± 0.030 |
| CNN + ECA, mean pool | 0.570 ± 0.076 | 0.500 ± 0.044 | 0.609 ± 0.122 | 0.421 ± 0.078 | 0.453 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 41.2 | 46.8 | 50.8 | 111.2 |
| CNN + ECA, mean pool | 44.0 | 44.0 | 63.4 | 98.6 |
