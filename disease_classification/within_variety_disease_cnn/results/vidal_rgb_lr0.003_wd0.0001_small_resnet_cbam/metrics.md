# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.558 ± 0.152 | 0.346 ± 0.218 | 0.582 ± 0.194 | 0.083 ± 0.018 | 0.130 ± 0.039 |
| small ResNet + CBAM, mean pool | 0.586 ± 0.077 | 0.308 ± 0.182 | 0.619 ± 0.107 | 0.080 ± 0.026 | 0.125 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9.0 | 17.0 | 93.6 | 130.4 |
| small ResNet + CBAM, mean pool | 8.0 | 18.0 | 85.4 | 138.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.468 ± 0.022 | 0.395 ± 0.029 | 0.631 ± 0.051 | 0.707 ± 0.028 | 0.507 ± 0.027 |
| small ResNet + CBAM, mean pool | 0.490 ± 0.011 | 0.442 ± 0.028 | 0.600 ± 0.043 | 0.713 ± 0.014 | 0.545 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 68.4 | 104.6 | 28.4 | 48.6 |
| small ResNet + CBAM, mean pool | 76.4 | 96.6 | 30.8 | 46.2 |
