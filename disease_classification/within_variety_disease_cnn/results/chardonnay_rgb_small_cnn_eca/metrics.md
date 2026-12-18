# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.538 ± 0.019 | 0.359 ± 0.090 | 0.709 ± 0.060 | 0.539 ± 0.021 | 0.426 ± 0.075 |
| CNN + ECA, mean pool | 0.542 ± 0.014 | 0.356 ± 0.128 | 0.720 ± 0.110 | 0.550 ± 0.023 | 0.420 ± 0.099 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 43.8 | 78.2 | 37.2 | 90.8 |
| CNN + ECA, mean pool | 43.4 | 78.6 | 35.8 | 92.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.610 ± 0.007 | 0.545 ± 0.062 | 0.644 ± 0.036 | 0.454 ± 0.009 | 0.495 ± 0.029 |
| CNN + ECA, mean pool | 0.593 ± 0.033 | 0.527 ± 0.049 | 0.628 ± 0.063 | 0.437 ± 0.031 | 0.477 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 48.0 | 40.0 | 57.6 | 104.4 |
| CNN + ECA, mean pool | 46.4 | 41.6 | 60.2 | 101.8 |
