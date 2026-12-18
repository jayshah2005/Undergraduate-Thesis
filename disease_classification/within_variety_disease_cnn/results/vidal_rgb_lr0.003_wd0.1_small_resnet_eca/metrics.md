# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.416 ± 0.129 | 0.454 ± 0.177 | 0.412 ± 0.161 | 0.080 ± 0.021 | 0.135 ± 0.038 |
| small ResNet + ECA, mean pool | 0.542 ± 0.095 | 0.385 ± 0.188 | 0.560 ± 0.120 | 0.088 ± 0.030 | 0.142 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11.8 | 14.2 | 131.8 | 92.2 |
| small ResNet + ECA, mean pool | 10.0 | 16.0 | 98.6 | 125.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.462 ± 0.021 | 0.397 ± 0.026 | 0.608 ± 0.036 | 0.694 ± 0.023 | 0.504 ± 0.025 |
| small ResNet + ECA, mean pool | 0.483 ± 0.033 | 0.424 ± 0.021 | 0.616 ± 0.085 | 0.715 ± 0.053 | 0.532 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 68.6 | 104.4 | 30.2 | 46.8 |
| small ResNet + ECA, mean pool | 73.4 | 99.6 | 29.6 | 47.4 |
