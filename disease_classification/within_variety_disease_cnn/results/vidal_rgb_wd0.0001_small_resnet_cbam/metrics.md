# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.566 ± 0.181 | 0.346 ± 0.242 | 0.592 ± 0.228 | 0.083 ± 0.025 | 0.129 ± 0.050 |
| small ResNet + CBAM, mean pool | 0.614 ± 0.099 | 0.308 ± 0.130 | 0.649 ± 0.124 | 0.090 ± 0.020 | 0.137 ± 0.036 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9.0 | 17.0 | 91.4 | 132.6 |
| small ResNet + CBAM, mean pool | 8.0 | 18.0 | 78.6 | 145.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.476 ± 0.008 | 0.405 ± 0.033 | 0.636 ± 0.060 | 0.716 ± 0.017 | 0.516 ± 0.023 |
| small ResNet + CBAM, mean pool | 0.477 ± 0.007 | 0.424 ± 0.046 | 0.595 ± 0.091 | 0.704 ± 0.025 | 0.528 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 70.0 | 103.0 | 28.0 | 49.0 |
| small ResNet + CBAM, mean pool | 73.4 | 99.6 | 31.2 | 45.8 |
