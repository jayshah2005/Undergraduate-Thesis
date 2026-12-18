# Disease CNN: CNN + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.538 ± 0.031 | 0.501 ± 0.172 | 0.566 ± 0.113 | 0.462 ± 0.035 | 0.472 ± 0.097 |
| CNN + CBAM, mean pool | 0.506 ± 0.085 | 0.460 ± 0.211 | 0.540 ± 0.109 | 0.420 ± 0.095 | 0.431 ± 0.143 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53.6 | 53.4 | 61.2 | 79.8 |
| CNN + CBAM, mean pool | 49.2 | 57.8 | 64.8 | 76.2 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.500 ± 0.018 | 0.356 ± 0.106 | 0.673 ± 0.096 | 0.564 ± 0.015 | 0.429 ± 0.083 |
| CNN + CBAM, mean pool | 0.510 ± 0.014 | 0.369 ± 0.145 | 0.680 ± 0.155 | 0.590 ± 0.047 | 0.438 ± 0.099 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48.0 | 87.0 | 37.0 | 76.0 |
| CNN + CBAM, mean pool | 49.8 | 85.2 | 36.2 | 76.8 |
