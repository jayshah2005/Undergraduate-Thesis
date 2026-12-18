# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.519 ± 0.067 | 0.568 ± 0.132 | 0.482 ± 0.153 | 0.458 ± 0.053 | 0.501 ± 0.071 |
| small ResNet + CBAM, mean pool | 0.498 ± 0.049 | 0.632 ± 0.116 | 0.396 ± 0.111 | 0.443 ± 0.041 | 0.518 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 60.8 | 46.2 | 73.0 | 68.0 |
| small ResNet + CBAM, mean pool | 67.6 | 39.4 | 85.2 | 55.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.485 ± 0.028 | 0.415 ± 0.141 | 0.568 ± 0.112 | 0.527 ± 0.036 | 0.456 ± 0.110 |
| small ResNet + CBAM, mean pool | 0.491 ± 0.021 | 0.363 ± 0.037 | 0.644 ± 0.032 | 0.549 ± 0.028 | 0.436 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 56.0 | 79.0 | 48.8 | 64.2 |
| small ResNet + CBAM, mean pool | 49.0 | 86.0 | 40.2 | 72.8 |
