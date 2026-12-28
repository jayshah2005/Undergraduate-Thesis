# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.633 ± 0.034 | 0.798 ± 0.033 | 0.577 ± 0.054 | 0.396 ± 0.022 | 0.528 ± 0.017 |
| small ResNet + ECA, mean pool | 0.651 ± 0.016 | 0.820 ± 0.070 | 0.592 ± 0.032 | 0.409 ± 0.014 | 0.545 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 204.4 | 51.6 | 314.2 | 427.8 |
| small ResNet + ECA, mean pool | 209.8 | 46.2 | 302.6 | 439.4 |
