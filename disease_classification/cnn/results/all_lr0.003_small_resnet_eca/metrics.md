# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.657 ± 0.018 | 0.617 ± 0.081 | 0.728 ± 0.101 | 0.806 ± 0.042 | 0.695 ± 0.039 |
| small ResNet + ECA, mean pool | 0.654 ± 0.009 | 0.600 ± 0.010 | 0.750 ± 0.020 | 0.809 ± 0.012 | 0.689 ± 0.008 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 393.2 | 243.8 | 98.2 | 262.8 |
| small ResNet + ECA, mean pool | 382.0 | 255.0 | 90.2 | 270.8 |
