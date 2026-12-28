# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.664 ± 0.016 | 0.821 ± 0.036 | 0.610 ± 0.032 | 0.421 ± 0.012 | 0.556 ± 0.008 |
| small ResNet + ECA, mean pool | 0.656 ± 0.017 | 0.820 ± 0.034 | 0.599 ± 0.019 | 0.414 ± 0.016 | 0.550 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 210.2 | 45.8 | 289.6 | 452.4 |
| small ResNet + ECA, mean pool | 209.8 | 46.2 | 297.2 | 444.8 |
