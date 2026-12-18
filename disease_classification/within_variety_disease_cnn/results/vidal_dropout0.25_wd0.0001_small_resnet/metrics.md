# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.492 ± 0.060 | 0.431 ± 0.126 | 0.499 ± 0.064 | 0.092 ± 0.026 | 0.151 ± 0.043 |
| small ResNet, mean pool | 0.452 ± 0.073 | 0.485 ± 0.160 | 0.448 ± 0.095 | 0.091 ± 0.022 | 0.153 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 11.2 | 14.8 | 112.2 | 111.8 |
| small ResNet, mean pool | 12.6 | 13.4 | 123.6 | 100.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.482 ± 0.074 | 0.403 ± 0.175 | 0.660 ± 0.161 | 0.738 ± 0.047 | 0.500 ± 0.154 |
| small ResNet, mean pool | 0.502 ± 0.052 | 0.467 ± 0.073 | 0.582 ± 0.028 | 0.712 ± 0.038 | 0.563 ± 0.065 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 69.8 | 103.2 | 26.2 | 50.8 |
| small ResNet, mean pool | 80.8 | 92.2 | 32.2 | 44.8 |
