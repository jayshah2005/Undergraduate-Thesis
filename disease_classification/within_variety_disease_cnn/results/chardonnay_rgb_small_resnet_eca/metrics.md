# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.571 ± 0.016 | 0.493 ± 0.045 | 0.645 ± 0.023 | 0.570 ± 0.015 | 0.528 ± 0.031 |
| small ResNet + ECA, mean pool | 0.556 ± 0.039 | 0.472 ± 0.066 | 0.636 ± 0.101 | 0.558 ± 0.051 | 0.508 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 60.2 | 61.8 | 45.4 | 82.6 |
| small ResNet + ECA, mean pool | 57.6 | 64.4 | 46.6 | 81.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.616 ± 0.020 | 0.484 ± 0.055 | 0.688 ± 0.042 | 0.458 ± 0.027 | 0.469 ± 0.032 |
| small ResNet + ECA, mean pool | 0.618 ± 0.019 | 0.516 ± 0.091 | 0.674 ± 0.055 | 0.462 ± 0.023 | 0.485 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 42.6 | 45.4 | 50.6 | 111.4 |
| small ResNet + ECA, mean pool | 45.4 | 42.6 | 52.8 | 109.2 |
