# Disease CNN: CNN + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.501 ± 0.070 | 0.325 ± 0.120 | 0.634 ± 0.164 | 0.409 ± 0.068 | 0.352 ± 0.090 |
| CNN + ECA, mean pool | 0.547 ± 0.037 | 0.387 ± 0.094 | 0.668 ± 0.126 | 0.481 ± 0.059 | 0.419 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 34.8 | 72.2 | 51.6 | 89.4 |
| CNN + ECA, mean pool | 41.4 | 65.6 | 46.8 | 94.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.502 ± 0.014 | 0.364 ± 0.061 | 0.665 ± 0.071 | 0.567 ± 0.026 | 0.441 ± 0.042 |
| CNN + ECA, mean pool | 0.493 ± 0.013 | 0.326 ± 0.053 | 0.692 ± 0.056 | 0.559 ± 0.021 | 0.410 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 49.2 | 85.8 | 37.8 | 75.2 |
| CNN + ECA, mean pool | 44.0 | 91.0 | 34.8 | 78.2 |
