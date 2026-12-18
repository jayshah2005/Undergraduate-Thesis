# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.546 ± 0.014 | 0.433 ± 0.073 | 0.653 ± 0.088 | 0.547 ± 0.024 | 0.479 ± 0.040 |
| CNN + CBAM, mean pool | 0.546 ± 0.038 | 0.431 ± 0.123 | 0.656 ± 0.105 | 0.544 ± 0.046 | 0.474 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 52.8 | 69.2 | 44.4 | 83.6 |
| CNN + CBAM, mean pool | 52.6 | 69.4 | 44.0 | 84.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.626 ± 0.023 | 0.459 ± 0.130 | 0.716 ± 0.077 | 0.467 ± 0.039 | 0.456 ± 0.075 |
| CNN + CBAM, mean pool | 0.619 ± 0.040 | 0.411 ± 0.133 | 0.732 ± 0.066 | 0.453 ± 0.065 | 0.425 ± 0.094 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 40.4 | 47.6 | 46.0 | 116.0 |
| CNN + CBAM, mean pool | 36.2 | 51.8 | 43.4 | 118.6 |
