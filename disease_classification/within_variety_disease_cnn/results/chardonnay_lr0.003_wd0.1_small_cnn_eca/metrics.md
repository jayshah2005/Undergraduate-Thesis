# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.554 ± 0.031 | 0.566 ± 0.060 | 0.544 ± 0.092 | 0.545 ± 0.036 | 0.553 ± 0.026 |
| CNN + ECA, mean pool | 0.545 ± 0.037 | 0.636 ± 0.074 | 0.458 ± 0.108 | 0.531 ± 0.032 | 0.576 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69.0 | 53.0 | 58.4 | 69.6 |
| CNN + ECA, mean pool | 77.6 | 44.4 | 69.4 | 58.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.606 ± 0.054 | 0.486 ± 0.075 | 0.672 ± 0.117 | 0.462 ± 0.083 | 0.465 ± 0.026 |
| CNN + ECA, mean pool | 0.570 ± 0.104 | 0.466 ± 0.069 | 0.626 ± 0.192 | 0.432 ± 0.100 | 0.436 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 42.8 | 45.2 | 53.2 | 108.8 |
| CNN + ECA, mean pool | 41.0 | 47.0 | 60.6 | 101.4 |
