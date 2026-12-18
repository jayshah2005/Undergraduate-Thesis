# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.557 ± 0.056 | 0.600 ± 0.101 | 0.525 ± 0.140 | 0.494 ± 0.042 | 0.537 ± 0.047 |
| small ResNet + ECA, mean pool | 0.537 ± 0.045 | 0.529 ± 0.037 | 0.543 ± 0.079 | 0.470 ± 0.042 | 0.497 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 64.2 | 42.8 | 67.0 | 74.0 |
| small ResNet + ECA, mean pool | 56.6 | 50.4 | 64.4 | 76.6 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.502 ± 0.033 | 0.354 ± 0.207 | 0.680 ± 0.190 | 0.550 ± 0.071 | 0.403 ± 0.196 |
| small ResNet + ECA, mean pool | 0.514 ± 0.042 | 0.431 ± 0.178 | 0.612 ± 0.143 | 0.563 ± 0.051 | 0.474 ± 0.137 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 47.8 | 87.2 | 36.2 | 76.8 |
| small ResNet + ECA, mean pool | 58.2 | 76.8 | 43.8 | 69.2 |
