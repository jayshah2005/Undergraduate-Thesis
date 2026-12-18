# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.544 ± 0.020 | 0.449 ± 0.121 | 0.634 ± 0.129 | 0.544 ± 0.033 | 0.484 ± 0.061 |
| CNN + ECA, mean pool | 0.522 ± 0.009 | 0.272 ± 0.055 | 0.761 ± 0.050 | 0.520 ± 0.017 | 0.355 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 54.8 | 67.2 | 46.8 | 81.2 |
| CNN + ECA, mean pool | 33.2 | 88.8 | 30.6 | 97.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.593 ± 0.032 | 0.509 ± 0.081 | 0.638 ± 0.076 | 0.436 ± 0.037 | 0.467 ± 0.036 |
| CNN + ECA, mean pool | 0.617 ± 0.009 | 0.477 ± 0.097 | 0.693 ± 0.054 | 0.456 ± 0.015 | 0.463 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 44.8 | 43.2 | 58.6 | 103.4 |
| CNN + ECA, mean pool | 42.0 | 46.0 | 49.8 | 112.2 |
