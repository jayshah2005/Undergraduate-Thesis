# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.661 ± 0.009 | 0.643 ± 0.028 | 0.691 ± 0.069 | 0.788 ± 0.032 | 0.708 ± 0.007 |
| small ResNet + CBAM, mean pool | 0.657 ± 0.006 | 0.611 ± 0.039 | 0.738 ± 0.055 | 0.806 ± 0.024 | 0.694 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 409.8 | 227.2 | 111.4 | 249.6 |
| small ResNet + CBAM, mean pool | 389.0 | 248.0 | 94.6 | 266.4 |
