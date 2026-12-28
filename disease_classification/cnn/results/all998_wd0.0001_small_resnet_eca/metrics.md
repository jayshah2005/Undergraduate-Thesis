# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.642 ± 0.015 | 0.820 ± 0.064 | 0.580 ± 0.029 | 0.403 ± 0.013 | 0.540 ± 0.023 |
| small ResNet + ECA, mean pool | 0.640 ± 0.037 | 0.815 ± 0.041 | 0.580 ± 0.061 | 0.403 ± 0.027 | 0.538 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 210.0 | 46.0 | 311.4 | 430.6 |
| small ResNet + ECA, mean pool | 208.6 | 47.4 | 312.0 | 430.0 |
