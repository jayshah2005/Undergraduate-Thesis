# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.543 ± 0.018 | 0.418 ± 0.065 | 0.662 ± 0.082 | 0.545 ± 0.028 | 0.470 ± 0.036 |
| CNN + ECA, mean pool | 0.549 ± 0.017 | 0.451 ± 0.105 | 0.642 ± 0.074 | 0.545 ± 0.014 | 0.489 ± 0.061 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 51.0 | 71.0 | 43.2 | 84.8 |
| CNN + ECA, mean pool | 55.0 | 67.0 | 45.8 | 82.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.602 ± 0.037 | 0.525 ± 0.074 | 0.643 ± 0.078 | 0.447 ± 0.039 | 0.480 ± 0.037 |
| CNN + ECA, mean pool | 0.631 ± 0.014 | 0.425 ± 0.107 | 0.743 ± 0.066 | 0.474 ± 0.023 | 0.443 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 46.2 | 41.8 | 57.8 | 104.2 |
| CNN + ECA, mean pool | 37.4 | 50.6 | 41.6 | 120.4 |
