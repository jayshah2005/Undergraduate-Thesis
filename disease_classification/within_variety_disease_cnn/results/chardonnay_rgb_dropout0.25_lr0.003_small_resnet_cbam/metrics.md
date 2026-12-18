# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.526 ± 0.028 | 0.393 ± 0.053 | 0.652 ± 0.072 | 0.521 ± 0.040 | 0.446 ± 0.036 |
| small ResNet + CBAM, mean pool | 0.526 ± 0.025 | 0.443 ± 0.081 | 0.606 ± 0.083 | 0.519 ± 0.028 | 0.474 ± 0.048 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 48.0 | 74.0 | 44.6 | 83.4 |
| small ResNet + CBAM, mean pool | 54.0 | 68.0 | 50.4 | 77.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.608 ± 0.023 | 0.482 ± 0.077 | 0.677 ± 0.043 | 0.447 ± 0.032 | 0.462 ± 0.045 |
| small ResNet + CBAM, mean pool | 0.626 ± 0.030 | 0.407 ± 0.062 | 0.746 ± 0.054 | 0.467 ± 0.048 | 0.433 ± 0.047 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 42.4 | 45.6 | 52.4 | 109.6 |
| small ResNet + CBAM, mean pool | 35.8 | 52.2 | 41.2 | 120.8 |
