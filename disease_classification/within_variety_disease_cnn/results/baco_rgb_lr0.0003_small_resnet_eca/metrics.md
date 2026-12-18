# Disease CNN: small ResNet + ECA, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.485 ± 0.075 | 0.492 ± 0.182 | 0.479 ± 0.235 | 0.443 ± 0.100 | 0.439 ± 0.082 |
| small ResNet + ECA, mean pool | 0.484 ± 0.060 | 0.507 ± 0.235 | 0.467 ± 0.160 | 0.401 ± 0.090 | 0.438 ± 0.153 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 52.6 | 54.4 | 73.4 | 67.6 |
| small ResNet + ECA, mean pool | 54.2 | 52.8 | 75.2 | 65.8 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.537 ± 0.021 | 0.502 ± 0.111 | 0.579 ± 0.098 | 0.588 ± 0.015 | 0.536 ± 0.064 |
| small ResNet + ECA, mean pool | 0.524 ± 0.021 | 0.507 ± 0.147 | 0.545 ± 0.141 | 0.572 ± 0.013 | 0.527 ± 0.087 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 67.8 | 67.2 | 47.6 | 65.4 |
| small ResNet + ECA, mean pool | 68.4 | 66.6 | 51.4 | 61.6 |
