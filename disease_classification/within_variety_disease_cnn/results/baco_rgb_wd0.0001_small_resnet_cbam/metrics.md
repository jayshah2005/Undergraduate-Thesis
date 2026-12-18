# Disease CNN: small ResNet + CBAM, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.465 ± 0.043 | 0.465 ± 0.230 | 0.465 ± 0.217 | 0.393 ± 0.040 | 0.407 ± 0.120 |
| small ResNet + CBAM, mean pool | 0.518 ± 0.019 | 0.336 ± 0.214 | 0.655 ± 0.170 | 0.409 ± 0.048 | 0.349 ± 0.141 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 49.8 | 57.2 | 75.4 | 65.6 |
| small ResNet + CBAM, mean pool | 36.0 | 71.0 | 48.6 | 92.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.503 ± 0.020 | 0.401 ± 0.104 | 0.625 ± 0.090 | 0.560 ± 0.015 | 0.462 ± 0.072 |
| small ResNet + CBAM, mean pool | 0.510 ± 0.018 | 0.443 ± 0.099 | 0.591 ± 0.113 | 0.566 ± 0.021 | 0.492 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 54.2 | 80.8 | 42.4 | 70.6 |
| small ResNet + CBAM, mean pool | 59.8 | 75.2 | 46.2 | 66.8 |
