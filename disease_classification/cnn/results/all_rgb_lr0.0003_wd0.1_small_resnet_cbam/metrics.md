# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.647 ± 0.019 | 0.583 ± 0.039 | 0.762 ± 0.048 | 0.813 ± 0.026 | 0.678 ± 0.024 |
| small ResNet + CBAM, mean pool | 0.661 ± 0.008 | 0.616 ± 0.024 | 0.741 ± 0.037 | 0.808 ± 0.017 | 0.699 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 371.2 | 265.8 | 86.0 | 275.0 |
| small ResNet + CBAM, mean pool | 392.2 | 244.8 | 93.4 | 267.6 |
