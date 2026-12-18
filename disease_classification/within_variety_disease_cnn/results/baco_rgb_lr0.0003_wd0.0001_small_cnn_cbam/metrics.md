# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.456 ± 0.043 | 0.456 ± 0.150 | 0.455 ± 0.152 | 0.385 ± 0.035 | 0.409 ± 0.092 |
| CNN + CBAM, mean pool | 0.484 ± 0.048 | 0.497 ± 0.326 | 0.474 ± 0.250 | 0.387 ± 0.109 | 0.411 ± 0.193 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48.8 | 58.2 | 76.8 | 64.2 |
| CNN + CBAM, mean pool | 53.2 | 53.8 | 74.2 | 66.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.492 ± 0.019 | 0.396 ± 0.094 | 0.607 ± 0.095 | 0.546 ± 0.021 | 0.454 ± 0.063 |
| CNN + CBAM, mean pool | 0.502 ± 0.022 | 0.369 ± 0.085 | 0.662 ± 0.085 | 0.567 ± 0.034 | 0.443 ± 0.059 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.4 | 81.6 | 44.4 | 68.6 |
| CNN + CBAM, mean pool | 49.8 | 85.2 | 38.2 | 74.8 |
