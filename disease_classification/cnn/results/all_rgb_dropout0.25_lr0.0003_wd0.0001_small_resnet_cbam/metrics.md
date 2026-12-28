# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.660 ± 0.010 | 0.607 ± 0.015 | 0.753 ± 0.041 | 0.813 ± 0.022 | 0.695 ± 0.008 |
| small ResNet + CBAM, mean pool | 0.664 ± 0.009 | 0.611 ± 0.025 | 0.756 ± 0.027 | 0.816 ± 0.011 | 0.699 ± 0.013 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 386.6 | 250.4 | 89.2 | 271.8 |
| small ResNet + CBAM, mean pool | 389.4 | 247.6 | 88.0 | 273.0 |
