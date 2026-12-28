# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.610 ± 0.023 | 0.842 ± 0.034 | 0.530 ± 0.039 | 0.383 ± 0.015 | 0.526 ± 0.013 |
| small ResNet + ECA, mean pool | 0.595 ± 0.017 | 0.861 ± 0.027 | 0.503 ± 0.027 | 0.374 ± 0.010 | 0.522 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 215.6 | 40.4 | 348.6 | 393.4 |
| small ResNet + ECA, mean pool | 220.4 | 35.6 | 368.6 | 373.4 |
