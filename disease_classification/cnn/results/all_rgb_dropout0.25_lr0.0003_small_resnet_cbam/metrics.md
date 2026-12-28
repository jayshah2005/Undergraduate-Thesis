# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.649 ± 0.004 | 0.586 ± 0.027 | 0.760 ± 0.048 | 0.813 ± 0.022 | 0.680 ± 0.010 |
| small ResNet + CBAM, mean pool | 0.659 ± 0.014 | 0.609 ± 0.011 | 0.747 ± 0.024 | 0.809 ± 0.016 | 0.695 ± 0.012 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 373.2 | 263.8 | 86.6 | 274.4 |
| small ResNet + CBAM, mean pool | 388.0 | 249.0 | 91.4 | 269.6 |
