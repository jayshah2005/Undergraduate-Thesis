# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.440 ± 0.115 | 0.462 ± 0.194 | 0.438 ± 0.149 | 0.083 ± 0.021 | 0.140 ± 0.039 |
| small ResNet + ECA, mean pool | 0.552 ± 0.085 | 0.408 ± 0.173 | 0.569 ± 0.101 | 0.098 ± 0.033 | 0.157 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12.0 | 14.0 | 126.0 | 98.0 |
| small ResNet + ECA, mean pool | 10.6 | 15.4 | 96.6 | 127.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.455 ± 0.009 | 0.378 ± 0.028 | 0.629 ± 0.043 | 0.696 ± 0.012 | 0.489 ± 0.022 |
| small ResNet + ECA, mean pool | 0.461 ± 0.014 | 0.407 ± 0.052 | 0.582 ± 0.078 | 0.688 ± 0.018 | 0.509 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 65.4 | 107.6 | 28.6 | 48.4 |
| small ResNet + ECA, mean pool | 70.4 | 102.6 | 32.2 | 44.8 |
