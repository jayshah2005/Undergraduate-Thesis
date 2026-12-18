# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.540 ± 0.025 | 0.561 ± 0.062 | 0.520 ± 0.079 | 0.529 ± 0.026 | 0.542 ± 0.029 |
| small ResNet + CBAM, mean pool | 0.568 ± 0.014 | 0.564 ± 0.021 | 0.572 ± 0.043 | 0.557 ± 0.017 | 0.560 ± 0.007 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 68.4 | 53.6 | 61.4 | 66.6 |
| small ResNet + CBAM, mean pool | 68.8 | 53.2 | 54.8 | 73.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.580 ± 0.053 | 0.439 ± 0.132 | 0.657 ± 0.150 | 0.419 ± 0.040 | 0.417 ± 0.044 |
| small ResNet + CBAM, mean pool | 0.577 ± 0.029 | 0.436 ± 0.047 | 0.653 ± 0.058 | 0.408 ± 0.029 | 0.420 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 38.6 | 49.4 | 55.6 | 106.4 |
| small ResNet + CBAM, mean pool | 38.4 | 49.6 | 56.2 | 105.8 |
