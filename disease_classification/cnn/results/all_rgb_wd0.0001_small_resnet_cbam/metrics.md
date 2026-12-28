# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.646 ± 0.010 | 0.574 ± 0.019 | 0.772 ± 0.026 | 0.817 ± 0.014 | 0.674 ± 0.012 |
| small ResNet + CBAM, mean pool | 0.660 ± 0.006 | 0.628 ± 0.017 | 0.717 ± 0.021 | 0.797 ± 0.008 | 0.702 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 365.6 | 271.4 | 82.2 | 278.8 |
| small ResNet + CBAM, mean pool | 400.0 | 237.0 | 102.0 | 259.0 |
