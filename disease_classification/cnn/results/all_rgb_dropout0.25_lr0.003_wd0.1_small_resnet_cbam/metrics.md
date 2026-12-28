# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.652 ± 0.010 | 0.595 ± 0.034 | 0.753 ± 0.042 | 0.810 ± 0.018 | 0.685 ± 0.018 |
| small ResNet + CBAM, mean pool | 0.644 ± 0.005 | 0.585 ± 0.017 | 0.748 ± 0.020 | 0.804 ± 0.008 | 0.677 ± 0.009 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 378.8 | 258.2 | 89.2 | 271.8 |
| small ResNet + CBAM, mean pool | 372.6 | 264.4 | 90.8 | 270.2 |
