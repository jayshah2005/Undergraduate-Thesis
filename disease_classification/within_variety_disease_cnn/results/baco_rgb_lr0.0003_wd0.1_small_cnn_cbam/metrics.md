# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.469 ± 0.048 | 0.469 ± 0.132 | 0.470 ± 0.137 | 0.399 ± 0.051 | 0.425 ± 0.086 |
| CNN + CBAM, mean pool | 0.471 ± 0.063 | 0.479 ± 0.330 | 0.465 ± 0.288 | 0.389 ± 0.102 | 0.395 ± 0.181 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 50.2 | 56.8 | 74.8 | 66.2 |
| CNN + CBAM, mean pool | 51.2 | 55.8 | 75.4 | 65.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.494 ± 0.014 | 0.394 ± 0.102 | 0.612 ± 0.096 | 0.548 ± 0.009 | 0.452 ± 0.073 |
| CNN + CBAM, mean pool | 0.514 ± 0.025 | 0.378 ± 0.096 | 0.676 ± 0.086 | 0.583 ± 0.030 | 0.453 ± 0.074 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.2 | 81.8 | 43.8 | 69.2 |
| CNN + CBAM, mean pool | 51.0 | 84.0 | 36.6 | 76.4 |
