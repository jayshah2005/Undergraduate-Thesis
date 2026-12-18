# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.540 ± 0.014 | 0.398 ± 0.111 | 0.675 ± 0.121 | 0.546 ± 0.029 | 0.450 ± 0.073 |
| CNN + ECA, mean pool | 0.540 ± 0.028 | 0.356 ± 0.102 | 0.716 ± 0.080 | 0.541 ± 0.049 | 0.423 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 48.6 | 73.4 | 41.6 | 86.4 |
| CNN + ECA, mean pool | 43.4 | 78.6 | 36.4 | 91.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.606 ± 0.024 | 0.466 ± 0.126 | 0.683 ± 0.081 | 0.443 ± 0.027 | 0.448 ± 0.071 |
| CNN + ECA, mean pool | 0.614 ± 0.007 | 0.491 ± 0.108 | 0.680 ± 0.068 | 0.454 ± 0.005 | 0.467 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 41.0 | 47.0 | 51.4 | 110.6 |
| CNN + ECA, mean pool | 43.2 | 44.8 | 51.8 | 110.2 |
