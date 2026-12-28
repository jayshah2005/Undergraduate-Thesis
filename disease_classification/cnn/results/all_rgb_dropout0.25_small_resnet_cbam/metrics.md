# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.651 ± 0.002 | 0.590 ± 0.016 | 0.759 ± 0.030 | 0.813 ± 0.015 | 0.684 ± 0.005 |
| small ResNet + CBAM, mean pool | 0.658 ± 0.010 | 0.625 ± 0.037 | 0.716 ± 0.043 | 0.796 ± 0.016 | 0.700 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 376.0 | 261.0 | 87.0 | 274.0 |
| small ResNet + CBAM, mean pool | 398.4 | 238.6 | 102.6 | 258.4 |
