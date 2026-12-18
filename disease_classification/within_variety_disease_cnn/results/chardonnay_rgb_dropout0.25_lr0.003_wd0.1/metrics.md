# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.538 ± 0.012 | 0.538 ± 0.088 | 0.539 ± 0.095 | 0.528 ± 0.015 | 0.529 ± 0.041 |
| CNN, mean pool | 0.542 ± 0.013 | 0.498 ± 0.070 | 0.584 ± 0.046 | 0.533 ± 0.009 | 0.513 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 65.6 | 56.4 | 59.0 | 69.0 |
| CNN, mean pool | 60.8 | 61.2 | 53.2 | 74.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.622 ± 0.028 | 0.523 ± 0.082 | 0.677 ± 0.074 | 0.470 ± 0.032 | 0.492 ± 0.037 |
| CNN, mean pool | 0.628 ± 0.030 | 0.509 ± 0.075 | 0.693 ± 0.070 | 0.477 ± 0.040 | 0.489 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 46.0 | 42.0 | 52.4 | 109.6 |
| CNN, mean pool | 44.8 | 43.2 | 49.8 | 112.2 |
