# Disease CNN: small ResNet, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.566 ± 0.026 | 0.479 ± 0.064 | 0.650 ± 0.091 | 0.570 ± 0.035 | 0.517 ± 0.034 |
| small ResNet, mean pool | 0.564 ± 0.016 | 0.472 ± 0.015 | 0.652 ± 0.043 | 0.565 ± 0.023 | 0.514 ± 0.006 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 58.4 | 63.6 | 44.8 | 83.2 |
| small ResNet, mean pool | 57.6 | 64.4 | 44.6 | 83.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.616 ± 0.050 | 0.493 ± 0.034 | 0.683 ± 0.088 | 0.465 ± 0.056 | 0.476 ± 0.027 |
| small ResNet, mean pool | 0.570 ± 0.064 | 0.545 ± 0.062 | 0.583 ± 0.117 | 0.422 ± 0.050 | 0.472 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 43.4 | 44.6 | 51.4 | 110.6 |
| small ResNet, mean pool | 48.0 | 40.0 | 67.6 | 94.4 |
