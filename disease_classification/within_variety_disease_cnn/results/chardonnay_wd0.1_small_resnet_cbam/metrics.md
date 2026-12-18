# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.543 ± 0.036 | 0.507 ± 0.093 | 0.578 ± 0.094 | 0.535 ± 0.044 | 0.517 ± 0.054 |
| small ResNet + CBAM, mean pool | 0.542 ± 0.017 | 0.546 ± 0.114 | 0.539 ± 0.106 | 0.531 ± 0.016 | 0.533 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 61.8 | 60.2 | 54.0 | 74.0 |
| small ResNet + CBAM, mean pool | 66.6 | 55.4 | 59.0 | 69.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.556 ± 0.069 | 0.402 ± 0.090 | 0.640 ± 0.135 | 0.385 ± 0.059 | 0.388 ± 0.056 |
| small ResNet + CBAM, mean pool | 0.570 ± 0.066 | 0.502 ± 0.026 | 0.607 ± 0.104 | 0.417 ± 0.059 | 0.454 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 35.4 | 52.6 | 58.4 | 103.6 |
| small ResNet + CBAM, mean pool | 44.2 | 43.8 | 63.6 | 98.4 |
