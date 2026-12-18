# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.661 ± 0.014 | 0.608 ± 0.035 | 0.753 ± 0.029 | 0.813 ± 0.011 | 0.696 ± 0.021 |
| small ResNet + CBAM, mean pool | 0.657 ± 0.014 | 0.615 ± 0.028 | 0.731 ± 0.031 | 0.802 ± 0.015 | 0.696 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 387.6 | 249.4 | 89.2 | 271.8 |
| small ResNet + CBAM, mean pool | 391.6 | 245.4 | 97.0 | 264.0 |
