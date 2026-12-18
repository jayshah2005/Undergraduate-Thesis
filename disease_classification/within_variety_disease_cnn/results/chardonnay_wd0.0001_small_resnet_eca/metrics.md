# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.529 ± 0.039 | 0.544 ± 0.095 | 0.514 ± 0.097 | 0.516 ± 0.040 | 0.527 ± 0.059 |
| small ResNet + ECA, mean pool | 0.545 ± 0.027 | 0.605 ± 0.103 | 0.487 ± 0.113 | 0.532 ± 0.032 | 0.562 ± 0.045 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 66.4 | 55.6 | 62.2 | 65.8 |
| small ResNet + ECA, mean pool | 73.8 | 48.2 | 65.6 | 62.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.576 ± 0.075 | 0.434 ± 0.204 | 0.653 ± 0.216 | 0.438 ± 0.081 | 0.398 ± 0.097 |
| small ResNet + ECA, mean pool | 0.571 ± 0.051 | 0.455 ± 0.080 | 0.635 ± 0.109 | 0.410 ± 0.056 | 0.426 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 38.2 | 49.8 | 56.2 | 105.8 |
| small ResNet + ECA, mean pool | 40.0 | 48.0 | 59.2 | 102.8 |
