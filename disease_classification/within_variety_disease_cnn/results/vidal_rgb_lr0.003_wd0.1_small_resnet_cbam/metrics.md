# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.542 ± 0.145 | 0.323 ± 0.182 | 0.568 ± 0.183 | 0.075 ± 0.016 | 0.119 ± 0.035 |
| small ResNet + CBAM, mean pool | 0.586 ± 0.081 | 0.308 ± 0.151 | 0.619 ± 0.107 | 0.082 ± 0.023 | 0.128 ± 0.041 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 8.4 | 17.6 | 96.8 | 127.2 |
| small ResNet + CBAM, mean pool | 8.0 | 18.0 | 85.4 | 138.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.468 ± 0.012 | 0.412 ± 0.046 | 0.595 ± 0.070 | 0.697 ± 0.015 | 0.516 ± 0.034 |
| small ResNet + CBAM, mean pool | 0.489 ± 0.007 | 0.439 ± 0.028 | 0.600 ± 0.046 | 0.712 ± 0.012 | 0.543 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 71.2 | 101.8 | 31.2 | 45.8 |
| small ResNet + CBAM, mean pool | 76.0 | 97.0 | 30.8 | 46.2 |
