# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.655 ± 0.015 | 0.597 ± 0.035 | 0.758 ± 0.042 | 0.814 ± 0.021 | 0.688 ± 0.020 |
| small ResNet + CBAM, mean pool | 0.659 ± 0.014 | 0.612 ± 0.063 | 0.741 ± 0.072 | 0.809 ± 0.025 | 0.695 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 380.2 | 256.8 | 87.4 | 273.6 |
| small ResNet + CBAM, mean pool | 389.8 | 247.2 | 93.4 | 267.6 |
