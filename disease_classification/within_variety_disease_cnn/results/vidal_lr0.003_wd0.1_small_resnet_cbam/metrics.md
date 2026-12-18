# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.410 ± 0.083 | 0.508 ± 0.057 | 0.398 ± 0.098 | 0.090 ± 0.007 | 0.152 ± 0.010 |
| small ResNet + CBAM, mean pool | 0.409 ± 0.104 | 0.492 ± 0.083 | 0.399 ± 0.123 | 0.088 ± 0.011 | 0.148 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 13.2 | 12.8 | 134.8 | 89.2 |
| small ResNet + CBAM, mean pool | 12.8 | 13.2 | 134.6 | 89.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.492 ± 0.019 | 0.468 ± 0.016 | 0.545 ± 0.067 | 0.699 ± 0.029 | 0.561 ± 0.014 |
| small ResNet + CBAM, mean pool | 0.517 ± 0.021 | 0.490 ± 0.070 | 0.577 ± 0.116 | 0.726 ± 0.032 | 0.582 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 81.0 | 92.0 | 35.0 | 42.0 |
| small ResNet + CBAM, mean pool | 84.8 | 88.2 | 32.6 | 44.4 |
