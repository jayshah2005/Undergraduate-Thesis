# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.497 ± 0.051 | 0.280 ± 0.158 | 0.703 ± 0.094 | 0.449 ± 0.110 | 0.335 ± 0.150 |
| CNN + CBAM, mean pool | 0.514 ± 0.033 | 0.393 ± 0.217 | 0.630 ± 0.195 | 0.498 ± 0.065 | 0.416 ± 0.146 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 34.2 | 87.8 | 38.0 | 90.0 |
| CNN + CBAM, mean pool | 48.0 | 74.0 | 47.4 | 80.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.625 ± 0.024 | 0.409 ± 0.087 | 0.742 ± 0.060 | 0.464 ± 0.037 | 0.431 ± 0.052 |
| CNN + CBAM, mean pool | 0.625 ± 0.010 | 0.468 ± 0.104 | 0.710 ± 0.052 | 0.466 ± 0.019 | 0.463 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 36.0 | 52.0 | 41.8 | 120.2 |
| CNN + CBAM, mean pool | 41.2 | 46.8 | 47.0 | 115.0 |
