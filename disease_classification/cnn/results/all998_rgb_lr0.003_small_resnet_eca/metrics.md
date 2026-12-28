# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.594 ± 0.031 | 0.842 ± 0.035 | 0.509 ± 0.049 | 0.372 ± 0.017 | 0.516 ± 0.015 |
| small ResNet + ECA, mean pool | 0.601 ± 0.009 | 0.873 ± 0.024 | 0.507 ± 0.015 | 0.379 ± 0.006 | 0.529 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 215.6 | 40.4 | 364.6 | 377.4 |
| small ResNet + ECA, mean pool | 223.4 | 32.6 | 365.6 | 376.4 |
