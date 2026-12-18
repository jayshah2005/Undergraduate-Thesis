# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.558 ± 0.025 | 0.484 ± 0.039 | 0.630 ± 0.021 | 0.554 ± 0.029 | 0.516 ± 0.034 |
| small ResNet + ECA, mean pool | 0.562 ± 0.039 | 0.590 ± 0.048 | 0.536 ± 0.103 | 0.552 ± 0.040 | 0.568 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 59.0 | 63.0 | 47.4 | 80.6 |
| small ResNet + ECA, mean pool | 72.0 | 50.0 | 59.4 | 68.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.594 ± 0.043 | 0.500 ± 0.063 | 0.646 ± 0.092 | 0.440 ± 0.048 | 0.464 ± 0.025 |
| small ResNet + ECA, mean pool | 0.604 ± 0.039 | 0.450 ± 0.059 | 0.688 ± 0.071 | 0.443 ± 0.045 | 0.444 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 44.0 | 44.0 | 57.4 | 104.6 |
| small ResNet + ECA, mean pool | 39.6 | 48.4 | 50.6 | 111.4 |
