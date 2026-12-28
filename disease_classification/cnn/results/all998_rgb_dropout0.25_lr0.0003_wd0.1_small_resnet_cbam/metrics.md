# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.619 ± 0.016 | 0.838 ± 0.036 | 0.544 ± 0.034 | 0.388 ± 0.008 | 0.531 ± 0.004 |
| small ResNet + CBAM, mean pool | 0.617 ± 0.019 | 0.852 ± 0.029 | 0.536 ± 0.034 | 0.388 ± 0.011 | 0.533 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 214.6 | 41.4 | 338.4 | 403.6 |
| small ResNet + CBAM, mean pool | 218.2 | 37.8 | 344.4 | 397.6 |
