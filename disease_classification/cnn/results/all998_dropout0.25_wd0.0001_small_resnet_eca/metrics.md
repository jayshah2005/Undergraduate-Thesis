# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.643 ± 0.028 | 0.794 ± 0.023 | 0.591 ± 0.039 | 0.402 ± 0.022 | 0.534 ± 0.020 |
| small ResNet + ECA, mean pool | 0.668 ± 0.014 | 0.805 ± 0.020 | 0.620 ± 0.015 | 0.423 ± 0.014 | 0.554 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 203.2 | 52.8 | 303.2 | 438.8 |
| small ResNet + ECA, mean pool | 206.2 | 49.8 | 282.0 | 460.0 |
