# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.480 ± 0.161 | 0.462 ± 0.165 | 0.482 ± 0.195 | 0.097 ± 0.027 | 0.157 ± 0.037 |
| CNN + CBAM, mean pool | 0.526 ± 0.202 | 0.408 ± 0.219 | 0.539 ± 0.249 | 0.088 ± 0.027 | 0.138 ± 0.057 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 12.0 | 14.0 | 116.0 | 108.0 |
| CNN + CBAM, mean pool | 10.6 | 15.4 | 103.2 | 120.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.489 ± 0.034 | 0.421 ± 0.053 | 0.642 ± 0.031 | 0.724 ± 0.023 | 0.531 ± 0.046 |
| CNN + CBAM, mean pool | 0.503 ± 0.041 | 0.446 ± 0.068 | 0.631 ± 0.101 | 0.734 ± 0.049 | 0.552 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 72.8 | 100.2 | 27.6 | 49.4 |
| CNN + CBAM, mean pool | 77.2 | 95.8 | 28.4 | 48.6 |
