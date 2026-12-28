# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.611 ± 0.006 | 0.825 ± 0.038 | 0.537 ± 0.016 | 0.381 ± 0.005 | 0.521 ± 0.012 |
| CNN + CBAM, mean pool | 0.614 ± 0.021 | 0.813 ± 0.027 | 0.545 ± 0.033 | 0.382 ± 0.014 | 0.520 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 211.2 | 44.8 | 343.4 | 398.6 |
| CNN + CBAM, mean pool | 208.2 | 47.8 | 337.6 | 404.4 |
