# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.606 ± 0.010 | 0.871 ± 0.015 | 0.515 ± 0.013 | 0.383 ± 0.007 | 0.532 ± 0.009 |
| small ResNet + ECA, mean pool | 0.618 ± 0.013 | 0.855 ± 0.028 | 0.536 ± 0.019 | 0.389 ± 0.009 | 0.534 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 223.0 | 33.0 | 359.8 | 382.2 |
| small ResNet + ECA, mean pool | 218.8 | 37.2 | 344.0 | 398.0 |
