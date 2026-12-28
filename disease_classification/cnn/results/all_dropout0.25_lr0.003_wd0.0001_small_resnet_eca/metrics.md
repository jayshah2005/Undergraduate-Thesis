# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.665 ± 0.016 | 0.657 ± 0.041 | 0.679 ± 0.042 | 0.784 ± 0.015 | 0.714 ± 0.022 |
| small ResNet + ECA, mean pool | 0.650 ± 0.026 | 0.593 ± 0.062 | 0.750 ± 0.054 | 0.809 ± 0.023 | 0.682 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 418.8 | 218.2 | 116.0 | 245.0 |
| small ResNet + ECA, mean pool | 377.6 | 259.4 | 90.2 | 270.8 |
