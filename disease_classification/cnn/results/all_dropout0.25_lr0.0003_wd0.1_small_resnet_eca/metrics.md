# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.638 ± 0.021 | 0.555 ± 0.042 | 0.783 ± 0.028 | 0.819 ± 0.014 | 0.661 ± 0.029 |
| small ResNet + ECA, mean pool | 0.660 ± 0.012 | 0.622 ± 0.043 | 0.729 ± 0.059 | 0.803 ± 0.024 | 0.700 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 353.6 | 283.4 | 78.2 | 282.8 |
| small ResNet + ECA, mean pool | 396.0 | 241.0 | 98.0 | 263.0 |
