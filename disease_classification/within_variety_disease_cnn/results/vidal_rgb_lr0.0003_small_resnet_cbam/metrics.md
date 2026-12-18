# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.576 ± 0.192 | 0.362 ± 0.282 | 0.601 ± 0.247 | 0.085 ± 0.023 | 0.131 ± 0.054 |
| small ResNet + CBAM, mean pool | 0.607 ± 0.078 | 0.308 ± 0.130 | 0.642 ± 0.101 | 0.087 ± 0.019 | 0.135 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9.4 | 16.6 | 89.4 | 134.6 |
| small ResNet + CBAM, mean pool | 8.0 | 18.0 | 80.2 | 143.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.472 ± 0.003 | 0.416 ± 0.038 | 0.597 ± 0.083 | 0.701 ± 0.021 | 0.521 ± 0.022 |
| small ResNet + CBAM, mean pool | 0.471 ± 0.006 | 0.402 ± 0.040 | 0.626 ± 0.079 | 0.710 ± 0.022 | 0.512 ± 0.026 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 72.0 | 101.0 | 31.0 | 46.0 |
| small ResNet + CBAM, mean pool | 69.6 | 103.4 | 28.8 | 48.2 |
