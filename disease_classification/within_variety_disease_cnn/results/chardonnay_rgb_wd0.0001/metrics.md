# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.560 ± 0.033 | 0.451 ± 0.104 | 0.664 ± 0.072 | 0.560 ± 0.035 | 0.495 ± 0.079 |
| CNN, mean pool | 0.555 ± 0.019 | 0.497 ± 0.042 | 0.611 ± 0.037 | 0.549 ± 0.023 | 0.521 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55.0 | 67.0 | 43.0 | 85.0 |
| CNN, mean pool | 60.6 | 61.4 | 49.8 | 78.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.618 ± 0.060 | 0.507 ± 0.066 | 0.679 ± 0.109 | 0.471 ± 0.061 | 0.484 ± 0.040 |
| CNN, mean pool | 0.628 ± 0.014 | 0.530 ± 0.057 | 0.681 ± 0.041 | 0.475 ± 0.017 | 0.500 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 44.6 | 43.4 | 52.0 | 110.0 |
| CNN, mean pool | 46.6 | 41.4 | 51.6 | 110.4 |
