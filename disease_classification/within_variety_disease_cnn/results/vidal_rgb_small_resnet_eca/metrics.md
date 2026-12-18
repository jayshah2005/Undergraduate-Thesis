# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.485 ± 0.119 | 0.485 ± 0.256 | 0.485 ± 0.156 | 0.095 ± 0.030 | 0.158 ± 0.053 |
| small ResNet + ECA, mean pool | 0.481 ± 0.069 | 0.385 ± 0.086 | 0.492 ± 0.082 | 0.081 ± 0.016 | 0.134 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12.6 | 13.4 | 115.4 | 108.6 |
| small ResNet + ECA, mean pool | 10.0 | 16.0 | 113.8 | 110.2 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.457 ± 0.009 | 0.405 ± 0.037 | 0.574 ± 0.060 | 0.682 ± 0.013 | 0.507 ± 0.027 |
| small ResNet + ECA, mean pool | 0.458 ± 0.014 | 0.412 ± 0.048 | 0.564 ± 0.084 | 0.681 ± 0.022 | 0.511 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70.0 | 103.0 | 32.8 | 44.2 |
| small ResNet + ECA, mean pool | 71.2 | 101.8 | 33.6 | 43.4 |
