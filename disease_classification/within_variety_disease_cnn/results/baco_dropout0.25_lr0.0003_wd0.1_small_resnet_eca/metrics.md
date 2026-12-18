# Disease CNN: small ResNet + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.505 ± 0.053 | 0.531 ± 0.191 | 0.485 ± 0.210 | 0.444 ± 0.040 | 0.469 ± 0.083 |
| small ResNet + ECA, mean pool | 0.487 ± 0.047 | 0.643 ± 0.134 | 0.369 ± 0.099 | 0.434 ± 0.043 | 0.516 ± 0.070 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 56.8 | 50.2 | 72.6 | 68.4 |
| small ResNet + ECA, mean pool | 68.8 | 38.2 | 89.0 | 52.0 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.491 ± 0.018 | 0.443 ± 0.106 | 0.549 ± 0.113 | 0.541 ± 0.018 | 0.481 ± 0.061 |
| small ResNet + ECA, mean pool | 0.501 ± 0.013 | 0.446 ± 0.113 | 0.566 ± 0.112 | 0.551 ± 0.008 | 0.487 ± 0.071 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 59.8 | 75.2 | 51.0 | 62.0 |
| small ResNet + ECA, mean pool | 60.2 | 74.8 | 49.0 | 64.0 |
