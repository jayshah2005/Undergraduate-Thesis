# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.655 ± 0.012 | 0.598 ± 0.038 | 0.755 ± 0.055 | 0.813 ± 0.027 | 0.688 ± 0.019 |
| small ResNet, mean pool | 0.671 ± 0.014 | 0.672 ± 0.029 | 0.668 ± 0.034 | 0.782 ± 0.013 | 0.722 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 381.0 | 256.0 | 88.4 | 272.6 |
| small ResNet, mean pool | 428.2 | 208.8 | 119.8 | 241.2 |
