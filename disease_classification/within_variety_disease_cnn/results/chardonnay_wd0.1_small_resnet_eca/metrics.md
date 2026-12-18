# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.550 ± 0.044 | 0.515 ± 0.164 | 0.584 ± 0.160 | 0.542 ± 0.053 | 0.516 ± 0.107 |
| small ResNet + ECA, mean pool | 0.549 ± 0.012 | 0.561 ± 0.084 | 0.537 ± 0.095 | 0.538 ± 0.019 | 0.545 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 62.8 | 59.2 | 53.2 | 74.8 |
| small ResNet + ECA, mean pool | 68.4 | 53.6 | 59.2 | 68.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.582 ± 0.056 | 0.416 ± 0.189 | 0.672 ± 0.181 | 0.426 ± 0.058 | 0.393 ± 0.098 |
| small ResNet + ECA, mean pool | 0.548 ± 0.025 | 0.482 ± 0.076 | 0.584 ± 0.071 | 0.387 ± 0.019 | 0.427 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 36.6 | 51.4 | 53.2 | 108.8 |
| small ResNet + ECA, mean pool | 42.4 | 45.6 | 67.4 | 94.6 |
