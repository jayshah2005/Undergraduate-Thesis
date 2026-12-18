# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.372 ± 0.092 | 0.469 ± 0.129 | 0.361 ± 0.117 | 0.077 ± 0.009 | 0.132 ± 0.018 |
| CNN + CBAM, mean pool | 0.470 ± 0.108 | 0.377 ± 0.120 | 0.481 ± 0.133 | 0.077 ± 0.008 | 0.126 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 12.2 | 13.8 | 143.2 | 80.8 |
| CNN + CBAM, mean pool | 9.8 | 16.2 | 116.2 | 107.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.490 ± 0.023 | 0.484 ± 0.067 | 0.504 ± 0.081 | 0.688 ± 0.011 | 0.566 ± 0.046 |
| CNN + CBAM, mean pool | 0.478 ± 0.040 | 0.432 ± 0.089 | 0.579 ± 0.089 | 0.698 ± 0.022 | 0.530 ± 0.071 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 83.8 | 89.2 | 38.2 | 38.8 |
| CNN + CBAM, mean pool | 74.8 | 98.2 | 32.4 | 44.6 |
