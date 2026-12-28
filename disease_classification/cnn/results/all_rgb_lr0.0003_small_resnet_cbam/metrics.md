# Disease CNN: small ResNet + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.648 ± 0.014 | 0.586 ± 0.030 | 0.757 ± 0.041 | 0.811 ± 0.021 | 0.680 ± 0.019 |
| small ResNet + CBAM, mean pool | 0.658 ± 0.008 | 0.609 ± 0.040 | 0.745 ± 0.053 | 0.810 ± 0.021 | 0.694 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 373.6 | 263.4 | 87.6 | 273.4 |
| small ResNet + CBAM, mean pool | 388.0 | 249.0 | 92.2 | 268.8 |
