# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.573 ± 0.078 | 0.377 ± 0.132 | 0.596 ± 0.102 | 0.095 ± 0.015 | 0.150 ± 0.032 |
| CNN + CBAM, mean pool | 0.482 ± 0.146 | 0.438 ± 0.140 | 0.487 ± 0.178 | 0.091 ± 0.008 | 0.149 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 9.8 | 16.2 | 90.6 | 133.4 |
| CNN + CBAM, mean pool | 11.4 | 14.6 | 114.8 | 109.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.471 ± 0.030 | 0.425 ± 0.059 | 0.574 ± 0.079 | 0.692 ± 0.027 | 0.525 ± 0.049 |
| CNN + CBAM, mean pool | 0.519 ± 0.055 | 0.516 ± 0.096 | 0.527 ± 0.043 | 0.708 ± 0.023 | 0.594 ± 0.071 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 73.6 | 99.4 | 32.8 | 44.2 |
| CNN + CBAM, mean pool | 89.2 | 83.8 | 36.4 | 40.6 |
