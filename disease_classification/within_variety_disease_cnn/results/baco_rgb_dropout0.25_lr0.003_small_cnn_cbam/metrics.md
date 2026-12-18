# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.521 ± 0.025 | 0.473 ± 0.088 | 0.557 ± 0.092 | 0.449 ± 0.026 | 0.457 ± 0.043 |
| CNN + CBAM, mean pool | 0.514 ± 0.048 | 0.550 ± 0.240 | 0.487 ± 0.220 | 0.445 ± 0.040 | 0.471 ± 0.135 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 50.6 | 56.4 | 62.4 | 78.6 |
| CNN + CBAM, mean pool | 58.8 | 48.2 | 72.4 | 68.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.506 ± 0.019 | 0.452 ± 0.070 | 0.572 ± 0.055 | 0.557 ± 0.019 | 0.497 ± 0.047 |
| CNN + CBAM, mean pool | 0.499 ± 0.016 | 0.399 ± 0.112 | 0.619 ± 0.144 | 0.563 ± 0.032 | 0.457 ± 0.072 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 61.0 | 74.0 | 48.4 | 64.6 |
| CNN + CBAM, mean pool | 53.8 | 81.2 | 43.0 | 70.0 |
