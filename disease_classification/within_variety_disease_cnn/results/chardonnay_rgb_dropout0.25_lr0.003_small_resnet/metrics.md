# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.561 ± 0.008 | 0.492 ± 0.087 | 0.627 ± 0.087 | 0.559 ± 0.015 | 0.519 ± 0.046 |
| small ResNet, mean pool | 0.562 ± 0.017 | 0.502 ± 0.092 | 0.620 ± 0.095 | 0.560 ± 0.027 | 0.525 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 60.0 | 62.0 | 47.8 | 80.2 |
| small ResNet, mean pool | 61.2 | 60.8 | 48.6 | 79.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.612 ± 0.025 | 0.468 ± 0.098 | 0.690 ± 0.082 | 0.453 ± 0.028 | 0.456 ± 0.043 |
| small ResNet, mean pool | 0.621 ± 0.019 | 0.377 ± 0.099 | 0.753 ± 0.076 | 0.457 ± 0.033 | 0.407 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 41.2 | 46.8 | 50.2 | 111.8 |
| small ResNet, mean pool | 33.2 | 54.8 | 40.0 | 122.0 |
