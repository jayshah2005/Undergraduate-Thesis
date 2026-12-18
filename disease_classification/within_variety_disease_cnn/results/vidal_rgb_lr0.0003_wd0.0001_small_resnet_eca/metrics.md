# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.686 ± 0.045 | 0.200 ± 0.096 | 0.743 ± 0.061 | 0.079 ± 0.019 | 0.113 ± 0.034 |
| small ResNet + ECA, mean pool | 0.571 ± 0.075 | 0.354 ± 0.096 | 0.596 ± 0.089 | 0.093 ± 0.018 | 0.147 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 5.2 | 20.8 | 57.6 | 166.4 |
| small ResNet + ECA, mean pool | 9.2 | 16.8 | 90.4 | 133.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.470 ± 0.020 | 0.420 ± 0.056 | 0.584 ± 0.076 | 0.695 ± 0.018 | 0.521 ± 0.042 |
| small ResNet + ECA, mean pool | 0.457 ± 0.013 | 0.378 ± 0.039 | 0.634 ± 0.051 | 0.699 ± 0.012 | 0.490 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 72.6 | 100.4 | 32.0 | 45.0 |
| small ResNet + ECA, mean pool | 65.4 | 107.6 | 28.2 | 48.8 |
