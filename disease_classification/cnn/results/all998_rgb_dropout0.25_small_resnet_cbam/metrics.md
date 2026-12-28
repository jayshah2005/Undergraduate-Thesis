# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.615 ± 0.016 | 0.857 ± 0.015 | 0.532 ± 0.024 | 0.387 ± 0.010 | 0.533 ± 0.008 |
| small ResNet + CBAM, mean pool | 0.620 ± 0.021 | 0.830 ± 0.022 | 0.548 ± 0.029 | 0.388 ± 0.015 | 0.529 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 219.4 | 36.6 | 347.4 | 394.6 |
| small ResNet + CBAM, mean pool | 212.6 | 43.4 | 335.4 | 406.6 |
