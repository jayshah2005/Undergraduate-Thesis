# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.633 ± 0.021 | 0.830 ± 0.055 | 0.565 ± 0.043 | 0.397 ± 0.012 | 0.537 ± 0.012 |
| CNN + CBAM, mean pool | 0.605 ± 0.032 | 0.843 ± 0.024 | 0.523 ± 0.048 | 0.380 ± 0.020 | 0.523 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 212.6 | 43.4 | 323.0 | 419.0 |
| CNN + CBAM, mean pool | 215.8 | 40.2 | 354.2 | 387.8 |
