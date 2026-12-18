# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.543 ± 0.023 | 0.448 ± 0.113 | 0.634 ± 0.133 | 0.545 ± 0.039 | 0.484 ± 0.053 |
| CNN + ECA, mean pool | 0.518 ± 0.014 | 0.279 ± 0.045 | 0.747 ± 0.034 | 0.511 ± 0.027 | 0.359 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 54.6 | 67.4 | 46.8 | 81.2 |
| CNN + ECA, mean pool | 34.0 | 88.0 | 32.4 | 95.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.594 ± 0.035 | 0.507 ± 0.076 | 0.642 ± 0.077 | 0.438 ± 0.041 | 0.467 ± 0.037 |
| CNN + ECA, mean pool | 0.622 ± 0.018 | 0.477 ± 0.094 | 0.700 ± 0.057 | 0.463 ± 0.023 | 0.467 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 44.6 | 43.4 | 58.0 | 104.0 |
| CNN + ECA, mean pool | 42.0 | 46.0 | 48.6 | 113.4 |
