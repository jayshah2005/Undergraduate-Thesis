# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.538 ± 0.044 | 0.295 ± 0.158 | 0.769 ± 0.088 | 0.525 ± 0.098 | 0.365 ± 0.156 |
| CNN + CBAM, mean pool | 0.523 ± 0.027 | 0.344 ± 0.140 | 0.694 ± 0.126 | 0.511 ± 0.062 | 0.399 ± 0.122 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 36.0 | 86.0 | 29.6 | 98.4 |
| CNN + CBAM, mean pool | 42.0 | 80.0 | 39.2 | 88.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.627 ± 0.031 | 0.502 ± 0.086 | 0.695 ± 0.084 | 0.478 ± 0.048 | 0.485 ± 0.032 |
| CNN + CBAM, mean pool | 0.599 ± 0.051 | 0.432 ± 0.171 | 0.690 ± 0.129 | 0.435 ± 0.065 | 0.419 ± 0.099 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 44.2 | 43.8 | 49.4 | 112.6 |
| CNN + CBAM, mean pool | 38.0 | 50.0 | 50.2 | 111.8 |
