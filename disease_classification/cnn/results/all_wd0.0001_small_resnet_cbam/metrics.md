# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.667 ± 0.020 | 0.639 ± 0.058 | 0.715 ± 0.053 | 0.800 ± 0.018 | 0.709 ± 0.031 |
| small ResNet + CBAM, mean pool | 0.646 ± 0.018 | 0.571 ± 0.049 | 0.778 ± 0.038 | 0.820 ± 0.013 | 0.672 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 407.0 | 230.0 | 102.8 | 258.2 |
| small ResNet + CBAM, mean pool | 363.8 | 273.2 | 80.2 | 280.8 |
