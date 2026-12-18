# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.655 ± 0.011 | 0.625 ± 0.033 | 0.706 ± 0.031 | 0.790 ± 0.010 | 0.698 ± 0.018 |
| small ResNet, mean pool | 0.653 ± 0.015 | 0.612 ± 0.032 | 0.725 ± 0.021 | 0.797 ± 0.007 | 0.692 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 398.4 | 238.6 | 106.0 | 255.0 |
| small ResNet, mean pool | 389.6 | 247.4 | 99.2 | 261.8 |
