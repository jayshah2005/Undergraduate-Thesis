# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.538 ± 0.022 | 0.543 ± 0.119 | 0.534 ± 0.142 | 0.531 ± 0.027 | 0.529 ± 0.055 |
| small ResNet + CBAM, mean pool | 0.528 ± 0.028 | 0.485 ± 0.156 | 0.569 ± 0.170 | 0.522 ± 0.030 | 0.488 ± 0.099 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66.2 | 55.8 | 59.6 | 68.4 |
| small ResNet + CBAM, mean pool | 59.2 | 62.8 | 55.2 | 72.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.569 ± 0.020 | 0.470 ± 0.121 | 0.622 ± 0.088 | 0.402 ± 0.018 | 0.429 ± 0.058 |
| small ResNet + CBAM, mean pool | 0.542 ± 0.062 | 0.473 ± 0.074 | 0.579 ± 0.133 | 0.389 ± 0.051 | 0.420 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 41.4 | 46.6 | 61.2 | 100.8 |
| small ResNet + CBAM, mean pool | 41.6 | 46.4 | 68.2 | 93.8 |
