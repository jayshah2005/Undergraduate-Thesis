# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.553 ± 0.057 | 0.617 ± 0.077 | 0.505 ± 0.100 | 0.488 ± 0.046 | 0.543 ± 0.049 |
| small ResNet + CBAM, mean pool | 0.556 ± 0.060 | 0.551 ± 0.093 | 0.560 ± 0.134 | 0.494 ± 0.052 | 0.516 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66.0 | 41.0 | 69.8 | 71.2 |
| small ResNet + CBAM, mean pool | 59.0 | 48.0 | 62.0 | 79.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.508 ± 0.012 | 0.458 ± 0.067 | 0.568 ± 0.083 | 0.561 ± 0.020 | 0.501 ± 0.039 |
| small ResNet + CBAM, mean pool | 0.483 ± 0.034 | 0.350 ± 0.058 | 0.642 ± 0.057 | 0.538 ± 0.044 | 0.422 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 61.8 | 73.2 | 48.8 | 64.2 |
| small ResNet + CBAM, mean pool | 47.2 | 87.8 | 40.4 | 72.6 |
