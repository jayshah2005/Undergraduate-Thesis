# Disease CNN: small ResNet + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.506 ± 0.056 | 0.570 ± 0.090 | 0.445 ± 0.064 | 0.494 ± 0.050 | 0.528 ± 0.064 |
| small ResNet + CBAM, mean pool | 0.537 ± 0.017 | 0.552 ± 0.128 | 0.522 ± 0.116 | 0.525 ± 0.018 | 0.532 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 69.6 | 52.4 | 71.0 | 57.0 |
| small ResNet + CBAM, mean pool | 67.4 | 54.6 | 61.2 | 66.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.596 ± 0.100 | 0.405 ± 0.105 | 0.700 ± 0.203 | 0.455 ± 0.083 | 0.412 ± 0.039 |
| small ResNet + CBAM, mean pool | 0.546 ± 0.064 | 0.505 ± 0.044 | 0.568 ± 0.116 | 0.395 ± 0.049 | 0.440 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 35.6 | 52.4 | 48.6 | 113.4 |
| small ResNet + CBAM, mean pool | 44.4 | 43.6 | 70.0 | 92.0 |
