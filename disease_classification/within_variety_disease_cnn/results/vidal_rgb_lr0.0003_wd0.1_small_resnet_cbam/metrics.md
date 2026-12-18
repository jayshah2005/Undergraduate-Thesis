# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.579 ± 0.186 | 0.377 ± 0.242 | 0.603 ± 0.235 | 0.096 ± 0.022 | 0.145 ± 0.043 |
| small ResNet + CBAM, mean pool | 0.611 ± 0.077 | 0.338 ± 0.183 | 0.643 ± 0.106 | 0.093 ± 0.025 | 0.145 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9.8 | 16.2 | 89.0 | 135.0 |
| small ResNet + CBAM, mean pool | 8.8 | 17.2 | 80.0 | 144.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.474 ± 0.009 | 0.417 ± 0.050 | 0.603 ± 0.100 | 0.706 ± 0.027 | 0.522 ± 0.033 |
| small ResNet + CBAM, mean pool | 0.466 ± 0.013 | 0.387 ± 0.050 | 0.642 ± 0.098 | 0.712 ± 0.031 | 0.499 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 72.2 | 100.8 | 30.6 | 46.4 |
| small ResNet + CBAM, mean pool | 67.0 | 106.0 | 27.6 | 49.4 |
