# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.619 ± 0.023 | 0.834 ± 0.055 | 0.545 ± 0.045 | 0.388 ± 0.013 | 0.529 ± 0.015 |
| CNN + CBAM, mean pool | 0.612 ± 0.014 | 0.818 ± 0.036 | 0.541 ± 0.027 | 0.381 ± 0.009 | 0.520 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 213.4 | 42.6 | 337.4 | 404.6 |
| CNN + CBAM, mean pool | 209.4 | 46.6 | 340.4 | 401.6 |
