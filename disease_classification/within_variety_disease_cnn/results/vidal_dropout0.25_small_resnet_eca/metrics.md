# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.400 ± 0.081 | 0.515 ± 0.126 | 0.387 ± 0.102 | 0.088 ± 0.010 | 0.150 ± 0.018 |
| small ResNet + ECA, mean pool | 0.371 ± 0.083 | 0.562 ± 0.084 | 0.349 ± 0.101 | 0.091 ± 0.006 | 0.157 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 13.4 | 12.6 | 137.4 | 86.6 |
| small ResNet + ECA, mean pool | 14.6 | 11.4 | 145.8 | 78.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.453 ± 0.029 | 0.397 ± 0.087 | 0.579 ± 0.109 | 0.681 ± 0.015 | 0.496 ± 0.072 |
| small ResNet + ECA, mean pool | 0.507 ± 0.048 | 0.494 ± 0.145 | 0.538 ± 0.180 | 0.714 ± 0.037 | 0.570 ± 0.103 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 68.6 | 104.4 | 32.4 | 44.6 |
| small ResNet + ECA, mean pool | 85.4 | 87.6 | 35.6 | 41.4 |
