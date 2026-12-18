# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.518 ± 0.149 | 0.346 ± 0.151 | 0.538 ± 0.183 | 0.078 ± 0.014 | 0.125 ± 0.029 |
| small ResNet + ECA, mean pool | 0.553 ± 0.076 | 0.323 ± 0.171 | 0.579 ± 0.103 | 0.078 ± 0.025 | 0.124 ± 0.046 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 9.0 | 17.0 | 103.4 | 120.6 |
| small ResNet + ECA, mean pool | 8.4 | 17.6 | 94.2 | 129.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.458 ± 0.025 | 0.397 ± 0.070 | 0.597 ± 0.083 | 0.690 ± 0.016 | 0.500 ± 0.059 |
| small ResNet + ECA, mean pool | 0.455 ± 0.018 | 0.382 ± 0.027 | 0.621 ± 0.060 | 0.694 ± 0.028 | 0.492 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 68.6 | 104.4 | 31.0 | 46.0 |
| small ResNet + ECA, mean pool | 66.0 | 107.0 | 29.2 | 47.8 |
