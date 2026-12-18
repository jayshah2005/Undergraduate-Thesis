# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.510 ± 0.035 | 0.316 ± 0.152 | 0.694 ± 0.117 | 0.488 ± 0.053 | 0.371 ± 0.120 |
| CNN + CBAM, mean pool | 0.509 ± 0.030 | 0.362 ± 0.218 | 0.648 ± 0.210 | 0.486 ± 0.064 | 0.388 ± 0.161 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 38.6 | 83.4 | 39.2 | 88.8 |
| CNN + CBAM, mean pool | 44.2 | 77.8 | 45.0 | 83.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.621 ± 0.022 | 0.468 ± 0.101 | 0.704 ± 0.078 | 0.464 ± 0.026 | 0.461 ± 0.046 |
| CNN + CBAM, mean pool | 0.627 ± 0.023 | 0.464 ± 0.106 | 0.716 ± 0.075 | 0.473 ± 0.033 | 0.462 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41.2 | 46.8 | 48.0 | 114.0 |
| CNN + CBAM, mean pool | 40.8 | 47.2 | 46.0 | 116.0 |
