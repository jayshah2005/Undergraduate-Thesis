# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.647 ± 0.012 | 0.587 ± 0.039 | 0.753 ± 0.045 | 0.809 ± 0.018 | 0.680 ± 0.022 |
| small ResNet + CBAM, mean pool | 0.663 ± 0.007 | 0.623 ± 0.030 | 0.734 ± 0.040 | 0.806 ± 0.017 | 0.702 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 374.2 | 262.8 | 89.2 | 271.8 |
| small ResNet + CBAM, mean pool | 397.0 | 240.0 | 96.0 | 265.0 |
