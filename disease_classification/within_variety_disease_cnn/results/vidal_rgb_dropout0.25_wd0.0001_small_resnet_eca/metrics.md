# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.527 ± 0.168 | 0.292 ± 0.175 | 0.554 ± 0.208 | 0.067 ± 0.013 | 0.105 ± 0.030 |
| small ResNet + ECA, mean pool | 0.554 ± 0.071 | 0.331 ± 0.186 | 0.579 ± 0.098 | 0.079 ± 0.028 | 0.126 ± 0.050 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 7.6 | 18.4 | 99.8 | 124.2 |
| small ResNet + ECA, mean pool | 8.6 | 17.4 | 94.2 | 129.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.458 ± 0.027 | 0.400 ± 0.071 | 0.590 ± 0.072 | 0.686 ± 0.002 | 0.502 ± 0.060 |
| small ResNet + ECA, mean pool | 0.460 ± 0.017 | 0.386 ± 0.018 | 0.626 ± 0.032 | 0.699 ± 0.022 | 0.497 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69.2 | 103.8 | 31.6 | 45.4 |
| small ResNet + ECA, mean pool | 66.8 | 106.2 | 28.8 | 48.2 |
