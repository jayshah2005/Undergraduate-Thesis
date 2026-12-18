# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.542 ± 0.015 | 0.479 ± 0.144 | 0.603 ± 0.120 | 0.536 ± 0.013 | 0.495 ± 0.093 |
| CNN, mean pool | 0.553 ± 0.021 | 0.528 ± 0.067 | 0.577 ± 0.065 | 0.544 ± 0.023 | 0.534 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 58.4 | 63.6 | 50.8 | 77.2 |
| CNN, mean pool | 64.4 | 57.6 | 54.2 | 73.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.626 ± 0.025 | 0.495 ± 0.094 | 0.696 ± 0.074 | 0.473 ± 0.030 | 0.479 ± 0.051 |
| CNN, mean pool | 0.617 ± 0.023 | 0.402 ± 0.076 | 0.733 ± 0.054 | 0.450 ± 0.032 | 0.422 ± 0.054 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43.6 | 44.4 | 49.2 | 112.8 |
| CNN, mean pool | 35.4 | 52.6 | 43.2 | 118.8 |
