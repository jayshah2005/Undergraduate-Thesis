# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.596 ± 0.015 | 0.868 ± 0.043 | 0.502 ± 0.029 | 0.376 ± 0.009 | 0.524 ± 0.012 |
| small ResNet + ECA, mean pool | 0.605 ± 0.019 | 0.860 ± 0.015 | 0.517 ± 0.031 | 0.381 ± 0.011 | 0.528 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 222.2 | 33.8 | 369.4 | 372.6 |
| small ResNet + ECA, mean pool | 220.2 | 35.8 | 358.2 | 383.8 |
