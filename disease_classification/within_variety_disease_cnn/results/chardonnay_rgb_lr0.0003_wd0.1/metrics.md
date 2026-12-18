# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.558 ± 0.031 | 0.359 ± 0.169 | 0.747 ± 0.107 | 0.569 ± 0.023 | 0.422 ± 0.147 |
| CNN, mean pool | 0.535 ± 0.033 | 0.426 ± 0.110 | 0.639 ± 0.106 | 0.531 ± 0.040 | 0.466 ± 0.083 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43.8 | 78.2 | 32.4 | 95.6 |
| CNN, mean pool | 52.0 | 70.0 | 46.2 | 81.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.610 ± 0.027 | 0.491 ± 0.101 | 0.675 ± 0.021 | 0.447 ± 0.040 | 0.467 ± 0.067 |
| CNN, mean pool | 0.602 ± 0.011 | 0.464 ± 0.034 | 0.678 ± 0.012 | 0.438 ± 0.016 | 0.450 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43.2 | 44.8 | 52.6 | 109.4 |
| CNN, mean pool | 40.8 | 47.2 | 52.2 | 109.8 |
