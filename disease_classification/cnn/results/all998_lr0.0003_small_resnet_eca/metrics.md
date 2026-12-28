# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.647 ± 0.027 | 0.830 ± 0.056 | 0.584 ± 0.037 | 0.408 ± 0.023 | 0.546 ± 0.028 |
| small ResNet + ECA, mean pool | 0.651 ± 0.012 | 0.799 ± 0.045 | 0.600 ± 0.023 | 0.408 ± 0.011 | 0.540 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 212.4 | 43.6 | 309.0 | 433.0 |
| small ResNet + ECA, mean pool | 204.6 | 51.4 | 297.0 | 445.0 |
