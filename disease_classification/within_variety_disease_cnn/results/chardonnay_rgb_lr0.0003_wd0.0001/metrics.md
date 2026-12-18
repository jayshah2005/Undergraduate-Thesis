# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.561 ± 0.033 | 0.367 ± 0.175 | 0.745 ± 0.107 | 0.572 ± 0.024 | 0.428 ± 0.151 |
| CNN, mean pool | 0.541 ± 0.030 | 0.421 ± 0.106 | 0.655 ± 0.096 | 0.538 ± 0.038 | 0.466 ± 0.081 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 44.8 | 77.2 | 32.6 | 95.4 |
| CNN, mean pool | 51.4 | 70.6 | 44.2 | 83.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.608 ± 0.032 | 0.468 ± 0.089 | 0.684 ± 0.048 | 0.445 ± 0.042 | 0.454 ± 0.057 |
| CNN, mean pool | 0.598 ± 0.015 | 0.486 ± 0.046 | 0.659 ± 0.040 | 0.437 ± 0.016 | 0.460 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41.2 | 46.8 | 51.2 | 110.8 |
| CNN, mean pool | 42.8 | 45.2 | 55.2 | 106.8 |
