# Disease CNN: small ResNet, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.547 ± 0.019 | 0.605 ± 0.069 | 0.492 ± 0.071 | 0.532 ± 0.018 | 0.565 ± 0.033 |
| small ResNet, mean pool | 0.533 ± 0.022 | 0.597 ± 0.068 | 0.472 ± 0.087 | 0.520 ± 0.022 | 0.554 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 73.8 | 48.2 | 65.0 | 63.0 |
| small ResNet, mean pool | 72.8 | 49.2 | 67.6 | 60.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.570 ± 0.044 | 0.436 ± 0.084 | 0.643 ± 0.107 | 0.406 ± 0.039 | 0.415 ± 0.031 |
| small ResNet, mean pool | 0.574 ± 0.037 | 0.491 ± 0.067 | 0.620 ± 0.087 | 0.417 ± 0.038 | 0.447 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 38.4 | 49.6 | 57.8 | 104.2 |
| small ResNet, mean pool | 43.2 | 44.8 | 61.6 | 100.4 |
