# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.635 ± 0.013 | 0.568 ± 0.030 | 0.752 ± 0.022 | 0.802 ± 0.009 | 0.665 ± 0.019 |
| small ResNet + CBAM, mean pool | 0.643 ± 0.011 | 0.591 ± 0.029 | 0.734 ± 0.041 | 0.797 ± 0.020 | 0.678 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 362.0 | 275.0 | 89.6 | 271.4 |
| small ResNet + CBAM, mean pool | 376.6 | 260.4 | 96.2 | 264.8 |
