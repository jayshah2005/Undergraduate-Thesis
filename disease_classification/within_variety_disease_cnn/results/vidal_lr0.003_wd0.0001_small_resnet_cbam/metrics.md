# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.406 ± 0.099 | 0.454 ± 0.199 | 0.400 ± 0.131 | 0.078 ± 0.020 | 0.132 ± 0.037 |
| small ResNet + CBAM, mean pool | 0.403 ± 0.087 | 0.492 ± 0.107 | 0.393 ± 0.109 | 0.086 ± 0.005 | 0.146 ± 0.011 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 11.8 | 14.2 | 134.4 | 89.6 |
| small ResNet + CBAM, mean pool | 12.8 | 13.2 | 136.0 | 88.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.487 ± 0.018 | 0.447 ± 0.037 | 0.577 ± 0.035 | 0.704 ± 0.011 | 0.546 ± 0.029 |
| small ResNet + CBAM, mean pool | 0.501 ± 0.021 | 0.483 ± 0.041 | 0.540 ± 0.077 | 0.704 ± 0.028 | 0.572 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 77.4 | 95.6 | 32.6 | 44.4 |
| small ResNet + CBAM, mean pool | 83.6 | 89.4 | 35.4 | 41.6 |
