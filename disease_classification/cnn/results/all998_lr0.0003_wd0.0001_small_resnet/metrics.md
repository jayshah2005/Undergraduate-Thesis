# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.650 ± 0.016 | 0.819 ± 0.049 | 0.592 ± 0.023 | 0.409 ± 0.015 | 0.545 ± 0.022 |
| small ResNet, mean pool | 0.634 ± 0.029 | 0.810 ± 0.029 | 0.574 ± 0.044 | 0.397 ± 0.020 | 0.532 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 209.6 | 46.4 | 302.6 | 439.4 |
| small ResNet, mean pool | 207.4 | 48.6 | 316.4 | 425.6 |
