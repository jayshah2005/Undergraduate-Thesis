# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.614 ± 0.014 | 0.820 ± 0.062 | 0.542 ± 0.038 | 0.382 ± 0.005 | 0.521 ± 0.013 |
| CNN + CBAM, mean pool | 0.609 ± 0.030 | 0.846 ± 0.045 | 0.527 ± 0.050 | 0.383 ± 0.018 | 0.526 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 210.0 | 46.0 | 339.6 | 402.4 |
| CNN + CBAM, mean pool | 216.6 | 39.4 | 350.8 | 391.2 |
