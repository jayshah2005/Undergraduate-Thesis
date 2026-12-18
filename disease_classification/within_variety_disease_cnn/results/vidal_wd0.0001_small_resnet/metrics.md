# Disease CNN: small ResNet, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.442 ± 0.178 | 0.469 ± 0.189 | 0.438 ± 0.217 | 0.092 ± 0.022 | 0.149 ± 0.030 |
| small ResNet, mean pool | 0.478 ± 0.130 | 0.415 ± 0.120 | 0.486 ± 0.158 | 0.087 ± 0.011 | 0.142 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 12.2 | 13.8 | 125.8 | 98.2 |
| small ResNet, mean pool | 10.8 | 15.2 | 115.2 | 108.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.488 ± 0.047 | 0.465 ± 0.117 | 0.540 ± 0.141 | 0.698 ± 0.031 | 0.549 ± 0.093 |
| small ResNet, mean pool | 0.498 ± 0.032 | 0.440 ± 0.046 | 0.626 ± 0.073 | 0.727 ± 0.038 | 0.547 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 80.4 | 92.6 | 35.4 | 41.6 |
| small ResNet, mean pool | 76.2 | 96.8 | 28.8 | 48.2 |
