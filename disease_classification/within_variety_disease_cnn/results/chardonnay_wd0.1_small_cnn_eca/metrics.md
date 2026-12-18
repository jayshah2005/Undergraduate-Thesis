# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.529 ± 0.021 | 0.582 ± 0.048 | 0.478 ± 0.063 | 0.516 ± 0.019 | 0.546 ± 0.023 |
| CNN + ECA, mean pool | 0.550 ± 0.017 | 0.566 ± 0.078 | 0.536 ± 0.091 | 0.539 ± 0.019 | 0.549 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 71.0 | 51.0 | 66.8 | 61.2 |
| CNN + ECA, mean pool | 69.0 | 53.0 | 59.4 | 68.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.622 ± 0.048 | 0.436 ± 0.063 | 0.723 ± 0.087 | 0.469 ± 0.061 | 0.448 ± 0.046 |
| CNN + ECA, mean pool | 0.511 ± 0.055 | 0.548 ± 0.075 | 0.491 ± 0.117 | 0.372 ± 0.033 | 0.441 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 38.4 | 49.6 | 44.8 | 117.2 |
| CNN + ECA, mean pool | 48.2 | 39.8 | 82.4 | 79.6 |
