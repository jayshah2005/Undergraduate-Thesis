# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.554 ± 0.015 | 0.521 ± 0.081 | 0.584 ± 0.088 | 0.546 ± 0.021 | 0.530 ± 0.036 |
| small ResNet + CBAM, mean pool | 0.559 ± 0.014 | 0.562 ± 0.028 | 0.556 ± 0.032 | 0.547 ± 0.015 | 0.554 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 63.6 | 58.4 | 53.2 | 74.8 |
| small ResNet + CBAM, mean pool | 68.6 | 53.4 | 56.8 | 71.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.597 ± 0.075 | 0.445 ± 0.113 | 0.679 ± 0.165 | 0.445 ± 0.065 | 0.435 ± 0.046 |
| small ResNet + CBAM, mean pool | 0.579 ± 0.038 | 0.470 ± 0.034 | 0.638 ± 0.066 | 0.417 ± 0.038 | 0.441 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 39.2 | 48.8 | 52.0 | 110.0 |
| small ResNet + CBAM, mean pool | 41.4 | 46.6 | 58.6 | 103.4 |
