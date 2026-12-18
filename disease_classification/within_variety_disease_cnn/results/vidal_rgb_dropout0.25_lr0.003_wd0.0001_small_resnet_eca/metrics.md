# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.478 ± 0.080 | 0.385 ± 0.082 | 0.489 ± 0.097 | 0.081 ± 0.012 | 0.133 ± 0.018 |
| small ResNet + ECA, mean pool | 0.476 ± 0.159 | 0.400 ± 0.188 | 0.485 ± 0.197 | 0.080 ± 0.017 | 0.131 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 10.0 | 16.0 | 114.4 | 109.6 |
| small ResNet + ECA, mean pool | 10.4 | 15.6 | 115.4 | 108.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.462 ± 0.006 | 0.395 ± 0.030 | 0.610 ± 0.056 | 0.696 ± 0.015 | 0.503 ± 0.022 |
| small ResNet + ECA, mean pool | 0.468 ± 0.011 | 0.405 ± 0.040 | 0.610 ± 0.076 | 0.702 ± 0.023 | 0.512 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 68.4 | 104.6 | 30.0 | 47.0 |
| small ResNet + ECA, mean pool | 70.0 | 103.0 | 30.0 | 47.0 |
