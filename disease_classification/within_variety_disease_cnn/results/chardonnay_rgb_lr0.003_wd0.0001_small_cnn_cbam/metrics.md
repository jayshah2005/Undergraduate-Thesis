# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.534 ± 0.022 | 0.426 ± 0.076 | 0.637 ± 0.103 | 0.533 ± 0.033 | 0.469 ± 0.038 |
| CNN + CBAM, mean pool | 0.537 ± 0.025 | 0.438 ± 0.091 | 0.631 ± 0.069 | 0.530 ± 0.028 | 0.476 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 52.0 | 70.0 | 46.4 | 81.6 |
| CNN + CBAM, mean pool | 53.4 | 68.6 | 47.2 | 80.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.641 ± 0.028 | 0.473 ± 0.113 | 0.732 ± 0.059 | 0.489 ± 0.039 | 0.476 ± 0.073 |
| CNN + CBAM, mean pool | 0.618 ± 0.033 | 0.436 ± 0.119 | 0.717 ± 0.077 | 0.455 ± 0.057 | 0.440 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41.6 | 46.4 | 43.4 | 118.6 |
| CNN + CBAM, mean pool | 38.4 | 49.6 | 45.8 | 116.2 |
