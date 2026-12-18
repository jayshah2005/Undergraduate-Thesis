# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.547 ± 0.043 | 0.361 ± 0.125 | 0.725 ± 0.045 | 0.542 ± 0.074 | 0.428 ± 0.117 |
| small ResNet + CBAM, mean pool | 0.543 ± 0.035 | 0.407 ± 0.098 | 0.673 ± 0.099 | 0.546 ± 0.045 | 0.460 ± 0.069 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 44.0 | 78.0 | 35.2 | 92.8 |
| small ResNet + CBAM, mean pool | 49.6 | 72.4 | 41.8 | 86.2 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.583 ± 0.040 | 0.334 ± 0.081 | 0.719 ± 0.062 | 0.392 ± 0.060 | 0.358 ± 0.066 |
| small ResNet + CBAM, mean pool | 0.566 ± 0.057 | 0.427 ± 0.095 | 0.641 ± 0.071 | 0.393 ± 0.071 | 0.408 ± 0.078 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 29.4 | 58.6 | 45.6 | 116.4 |
| small ResNet + CBAM, mean pool | 37.6 | 50.4 | 58.2 | 103.8 |
