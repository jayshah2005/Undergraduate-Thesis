# Disease CNN: small ResNet, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.542 ± 0.060 | 0.479 ± 0.093 | 0.590 ± 0.159 | 0.478 ± 0.050 | 0.472 ± 0.043 |
| small ResNet, mean pool | 0.548 ± 0.012 | 0.520 ± 0.104 | 0.570 ± 0.075 | 0.477 ± 0.016 | 0.494 ± 0.053 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 51.2 | 55.8 | 57.8 | 83.2 |
| small ResNet, mean pool | 55.6 | 51.4 | 60.6 | 80.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.516 ± 0.024 | 0.422 ± 0.087 | 0.628 ± 0.152 | 0.587 ± 0.050 | 0.483 ± 0.041 |
| small ResNet, mean pool | 0.516 ± 0.013 | 0.464 ± 0.079 | 0.579 ± 0.106 | 0.571 ± 0.021 | 0.508 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57.0 | 78.0 | 42.0 | 71.0 |
| small ResNet, mean pool | 62.6 | 72.4 | 47.6 | 65.4 |
