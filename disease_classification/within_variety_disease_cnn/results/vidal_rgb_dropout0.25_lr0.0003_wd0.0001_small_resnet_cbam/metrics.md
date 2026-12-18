# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.596 ± 0.151 | 0.323 ± 0.225 | 0.628 ± 0.188 | 0.102 ± 0.049 | 0.133 ± 0.058 |
| small ResNet + CBAM, mean pool | 0.562 ± 0.086 | 0.408 ± 0.186 | 0.579 ± 0.117 | 0.096 ± 0.024 | 0.153 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 8.4 | 17.6 | 83.4 | 140.6 |
| small ResNet + CBAM, mean pool | 10.6 | 15.4 | 94.2 | 129.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.468 ± 0.014 | 0.395 ± 0.045 | 0.631 ± 0.062 | 0.708 ± 0.013 | 0.506 ± 0.034 |
| small ResNet + CBAM, mean pool | 0.466 ± 0.010 | 0.394 ± 0.042 | 0.629 ± 0.089 | 0.707 ± 0.029 | 0.504 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 68.4 | 104.6 | 28.4 | 48.6 |
| small ResNet + CBAM, mean pool | 68.2 | 104.8 | 28.6 | 48.4 |
