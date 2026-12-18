# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.547 ± 0.012 | 0.561 ± 0.095 | 0.534 ± 0.109 | 0.537 ± 0.020 | 0.544 ± 0.037 |
| small ResNet + CBAM, mean pool | 0.572 ± 0.017 | 0.520 ± 0.101 | 0.622 ± 0.097 | 0.569 ± 0.023 | 0.539 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 68.4 | 53.6 | 59.6 | 68.4 |
| small ResNet + CBAM, mean pool | 63.4 | 58.6 | 48.4 | 79.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.570 ± 0.079 | 0.384 ± 0.117 | 0.672 ± 0.179 | 0.407 ± 0.063 | 0.381 ± 0.049 |
| small ResNet + CBAM, mean pool | 0.578 ± 0.087 | 0.500 ± 0.046 | 0.620 ± 0.153 | 0.433 ± 0.080 | 0.458 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 33.8 | 54.2 | 53.2 | 108.8 |
| small ResNet + CBAM, mean pool | 44.0 | 44.0 | 61.6 | 100.4 |
