# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.634 ± 0.011 | 0.818 ± 0.041 | 0.570 ± 0.006 | 0.396 ± 0.012 | 0.534 ± 0.019 |
| small ResNet, mean pool | 0.631 ± 0.023 | 0.802 ± 0.037 | 0.572 ± 0.030 | 0.393 ± 0.019 | 0.527 ± 0.022 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 209.4 | 46.6 | 318.8 | 423.2 |
| small ResNet, mean pool | 205.4 | 50.6 | 317.6 | 424.4 |
