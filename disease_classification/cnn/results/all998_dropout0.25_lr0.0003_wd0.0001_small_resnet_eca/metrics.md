# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.644 ± 0.015 | 0.830 ± 0.045 | 0.580 ± 0.019 | 0.405 ± 0.014 | 0.545 ± 0.021 |
| small ResNet + ECA, mean pool | 0.635 ± 0.022 | 0.813 ± 0.028 | 0.573 ± 0.035 | 0.397 ± 0.016 | 0.534 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 212.6 | 43.4 | 311.8 | 430.2 |
| small ResNet + ECA, mean pool | 208.2 | 47.8 | 316.6 | 425.4 |
