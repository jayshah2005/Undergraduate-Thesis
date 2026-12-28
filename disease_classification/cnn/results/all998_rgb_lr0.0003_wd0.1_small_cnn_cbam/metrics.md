# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.629 ± 0.017 | 0.859 ± 0.014 | 0.549 ± 0.026 | 0.397 ± 0.011 | 0.543 ± 0.009 |
| CNN + CBAM, mean pool | 0.616 ± 0.018 | 0.852 ± 0.034 | 0.535 ± 0.032 | 0.387 ± 0.011 | 0.532 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 220.0 | 36.0 | 334.4 | 407.6 |
| CNN + CBAM, mean pool | 218.0 | 38.0 | 345.4 | 396.6 |
