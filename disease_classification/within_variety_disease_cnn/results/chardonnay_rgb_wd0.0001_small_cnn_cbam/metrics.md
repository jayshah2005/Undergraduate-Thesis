# Disease CNN: CNN + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.500 ± 0.033 | 0.311 ± 0.151 | 0.680 ± 0.127 | 0.475 ± 0.044 | 0.363 ± 0.118 |
| CNN + CBAM, mean pool | 0.532 ± 0.027 | 0.369 ± 0.151 | 0.688 ± 0.116 | 0.522 ± 0.055 | 0.420 ± 0.120 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 38.0 | 84.0 | 41.0 | 87.0 |
| CNN + CBAM, mean pool | 45.0 | 77.0 | 40.0 | 88.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.638 ± 0.008 | 0.432 ± 0.127 | 0.751 ± 0.074 | 0.486 ± 0.013 | 0.448 ± 0.080 |
| CNN + CBAM, mean pool | 0.618 ± 0.037 | 0.450 ± 0.083 | 0.710 ± 0.091 | 0.464 ± 0.048 | 0.452 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 38.0 | 50.0 | 40.4 | 121.6 |
| CNN + CBAM, mean pool | 39.6 | 48.4 | 47.0 | 115.0 |
