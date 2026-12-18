# Disease CNN: small ResNet + ECA, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.612 ± 0.035 | 0.246 ± 0.064 | 0.654 ± 0.037 | 0.077 ± 0.022 | 0.117 ± 0.033 |
| small ResNet + ECA, mean pool | 0.532 ± 0.096 | 0.400 ± 0.135 | 0.547 ± 0.120 | 0.092 ± 0.016 | 0.148 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 6.4 | 19.6 | 77.4 | 146.6 |
| small ResNet + ECA, mean pool | 10.4 | 15.6 | 101.4 | 122.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.458 ± 0.014 | 0.406 ± 0.047 | 0.577 ± 0.072 | 0.684 ± 0.015 | 0.508 ± 0.034 |
| small ResNet + ECA, mean pool | 0.454 ± 0.018 | 0.355 ± 0.050 | 0.675 ± 0.086 | 0.714 ± 0.031 | 0.472 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 70.2 | 102.8 | 32.6 | 44.4 |
| small ResNet + ECA, mean pool | 61.4 | 111.6 | 25.0 | 52.0 |
