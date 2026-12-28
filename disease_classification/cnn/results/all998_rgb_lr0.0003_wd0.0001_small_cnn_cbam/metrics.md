# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.640 ± 0.008 | 0.839 ± 0.034 | 0.572 ± 0.019 | 0.403 ± 0.006 | 0.545 ± 0.010 |
| CNN + CBAM, mean pool | 0.633 ± 0.011 | 0.844 ± 0.030 | 0.561 ± 0.021 | 0.399 ± 0.007 | 0.541 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 214.8 | 41.2 | 317.6 | 424.4 |
| CNN + CBAM, mean pool | 216.0 | 40.0 | 326.0 | 416.0 |
