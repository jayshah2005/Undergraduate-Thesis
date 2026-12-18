# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.522 ± 0.043 | 0.544 ± 0.125 | 0.502 ± 0.160 | 0.514 ± 0.042 | 0.521 ± 0.065 |
| small ResNet + CBAM, mean pool | 0.552 ± 0.007 | 0.492 ± 0.112 | 0.609 ± 0.115 | 0.549 ± 0.019 | 0.512 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 66.4 | 55.6 | 63.8 | 64.2 |
| small ResNet + CBAM, mean pool | 60.0 | 62.0 | 50.0 | 78.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.557 ± 0.042 | 0.432 ± 0.048 | 0.625 ± 0.082 | 0.389 ± 0.039 | 0.407 ± 0.023 |
| small ResNet + CBAM, mean pool | 0.526 ± 0.071 | 0.491 ± 0.080 | 0.544 ± 0.150 | 0.383 ± 0.066 | 0.421 ± 0.015 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 38.0 | 50.0 | 60.8 | 101.2 |
| small ResNet + CBAM, mean pool | 43.2 | 44.8 | 73.8 | 88.2 |
