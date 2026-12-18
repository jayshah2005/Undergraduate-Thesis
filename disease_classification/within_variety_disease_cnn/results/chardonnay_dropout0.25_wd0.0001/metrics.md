# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.546 ± 0.024 | 0.566 ± 0.071 | 0.528 ± 0.098 | 0.536 ± 0.028 | 0.548 ± 0.028 |
| CNN, mean pool | 0.554 ± 0.032 | 0.544 ± 0.064 | 0.562 ± 0.079 | 0.544 ± 0.035 | 0.542 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69.0 | 53.0 | 60.4 | 67.6 |
| CNN, mean pool | 66.4 | 55.6 | 56.0 | 72.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.574 ± 0.076 | 0.416 ± 0.109 | 0.659 ± 0.137 | 0.409 ± 0.087 | 0.405 ± 0.077 |
| CNN, mean pool | 0.542 ± 0.033 | 0.500 ± 0.072 | 0.565 ± 0.089 | 0.387 ± 0.020 | 0.433 ± 0.021 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 36.6 | 51.4 | 55.2 | 106.8 |
| CNN, mean pool | 44.0 | 44.0 | 70.4 | 91.6 |
