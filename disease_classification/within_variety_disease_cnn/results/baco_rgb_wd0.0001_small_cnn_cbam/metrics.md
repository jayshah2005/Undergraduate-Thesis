# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.468 ± 0.052 | 0.419 ± 0.189 | 0.505 ± 0.135 | 0.371 ± 0.097 | 0.387 ± 0.145 |
| CNN + CBAM, mean pool | 0.543 ± 0.053 | 0.432 ± 0.198 | 0.627 ± 0.145 | 0.461 ± 0.079 | 0.432 ± 0.133 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 44.8 | 62.2 | 69.8 | 71.2 |
| CNN + CBAM, mean pool | 46.2 | 60.8 | 52.6 | 88.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.506 ± 0.017 | 0.394 ± 0.115 | 0.641 ± 0.121 | 0.569 ± 0.025 | 0.457 ± 0.078 |
| CNN + CBAM, mean pool | 0.519 ± 0.023 | 0.436 ± 0.107 | 0.618 ± 0.139 | 0.585 ± 0.042 | 0.490 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.2 | 81.8 | 40.6 | 72.4 |
| CNN + CBAM, mean pool | 58.8 | 76.2 | 43.2 | 69.8 |
