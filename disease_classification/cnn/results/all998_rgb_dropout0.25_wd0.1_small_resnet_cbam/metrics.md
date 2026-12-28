# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.622 ± 0.011 | 0.853 ± 0.028 | 0.543 ± 0.020 | 0.392 ± 0.008 | 0.537 ± 0.009 |
| small ResNet + CBAM, mean pool | 0.611 ± 0.010 | 0.829 ± 0.018 | 0.536 ± 0.014 | 0.381 ± 0.007 | 0.522 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 218.4 | 37.6 | 339.4 | 402.6 |
| small ResNet + CBAM, mean pool | 212.2 | 43.8 | 344.6 | 397.4 |
