# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.539 ± 0.013 | 0.454 ± 0.128 | 0.620 ± 0.125 | 0.536 ± 0.022 | 0.483 ± 0.070 |
| CNN + CBAM, mean pool | 0.560 ± 0.021 | 0.449 ± 0.045 | 0.666 ± 0.031 | 0.561 ± 0.026 | 0.498 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 55.4 | 66.6 | 48.6 | 79.4 |
| CNN + CBAM, mean pool | 54.8 | 67.2 | 42.8 | 85.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.610 ± 0.019 | 0.480 ± 0.069 | 0.680 ± 0.055 | 0.450 ± 0.022 | 0.462 ± 0.033 |
| CNN + CBAM, mean pool | 0.636 ± 0.019 | 0.400 ± 0.156 | 0.764 ± 0.102 | 0.483 ± 0.032 | 0.424 ± 0.088 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 42.2 | 45.8 | 51.8 | 110.2 |
| CNN + CBAM, mean pool | 35.2 | 52.8 | 38.2 | 123.8 |
