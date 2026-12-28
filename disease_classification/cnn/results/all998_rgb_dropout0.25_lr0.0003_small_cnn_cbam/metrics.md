# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.625 ± 0.010 | 0.849 ± 0.022 | 0.548 ± 0.019 | 0.393 ± 0.006 | 0.538 ± 0.005 |
| CNN + CBAM, mean pool | 0.633 ± 0.009 | 0.841 ± 0.039 | 0.561 ± 0.023 | 0.398 ± 0.005 | 0.540 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 217.4 | 38.6 | 335.4 | 406.6 |
| CNN + CBAM, mean pool | 215.4 | 40.6 | 325.8 | 416.2 |
