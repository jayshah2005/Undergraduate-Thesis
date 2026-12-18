# Disease CNN: small ResNet + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.532 ± 0.035 | 0.484 ± 0.171 | 0.578 ± 0.167 | 0.524 ± 0.057 | 0.489 ± 0.103 |
| small ResNet + ECA, mean pool | 0.556 ± 0.022 | 0.556 ± 0.050 | 0.556 ± 0.082 | 0.547 ± 0.027 | 0.549 ± 0.017 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 59.0 | 63.0 | 54.0 | 74.0 |
| small ResNet + ECA, mean pool | 67.8 | 54.2 | 56.8 | 71.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.570 ± 0.078 | 0.452 ± 0.099 | 0.635 ± 0.151 | 0.420 ± 0.096 | 0.425 ± 0.052 |
| small ResNet + ECA, mean pool | 0.547 ± 0.071 | 0.502 ± 0.126 | 0.572 ± 0.162 | 0.397 ± 0.048 | 0.434 ± 0.055 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 39.8 | 48.2 | 59.2 | 102.8 |
| small ResNet + ECA, mean pool | 44.2 | 43.8 | 69.4 | 92.6 |
