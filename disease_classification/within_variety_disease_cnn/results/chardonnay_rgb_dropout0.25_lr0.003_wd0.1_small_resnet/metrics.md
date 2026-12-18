# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.546 ± 0.034 | 0.467 ± 0.042 | 0.622 ± 0.061 | 0.542 ± 0.041 | 0.501 ± 0.033 |
| small ResNet, mean pool | 0.570 ± 0.010 | 0.520 ± 0.088 | 0.617 ± 0.085 | 0.566 ± 0.017 | 0.538 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 57.0 | 65.0 | 48.4 | 79.6 |
| small ResNet, mean pool | 63.4 | 58.6 | 49.0 | 79.0 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.614 ± 0.018 | 0.500 ± 0.102 | 0.675 ± 0.078 | 0.457 ± 0.018 | 0.473 ± 0.042 |
| small ResNet, mean pool | 0.627 ± 0.016 | 0.389 ± 0.086 | 0.757 ± 0.053 | 0.465 ± 0.027 | 0.419 ± 0.056 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 44.0 | 44.0 | 52.6 | 109.4 |
| small ResNet, mean pool | 34.2 | 53.8 | 39.4 | 122.6 |
