# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.642 ± 0.013 | 0.590 ± 0.044 | 0.732 ± 0.049 | 0.797 ± 0.020 | 0.677 ± 0.024 |
| small ResNet + CBAM, mean pool | 0.655 ± 0.014 | 0.606 ± 0.025 | 0.740 ± 0.026 | 0.805 ± 0.014 | 0.691 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 376.0 | 261.0 | 96.6 | 264.4 |
| small ResNet + CBAM, mean pool | 386.2 | 250.8 | 93.8 | 267.2 |
