# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.548 ± 0.021 | 0.420 ± 0.066 | 0.670 ± 0.080 | 0.552 ± 0.032 | 0.473 ± 0.040 |
| small ResNet + CBAM, mean pool | 0.534 ± 0.007 | 0.428 ± 0.114 | 0.636 ± 0.107 | 0.530 ± 0.009 | 0.466 ± 0.067 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 51.2 | 70.8 | 42.2 | 85.8 |
| small ResNet + CBAM, mean pool | 52.2 | 69.8 | 46.6 | 81.4 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.619 ± 0.023 | 0.352 ± 0.065 | 0.764 ± 0.047 | 0.449 ± 0.042 | 0.392 ± 0.046 |
| small ResNet + CBAM, mean pool | 0.588 ± 0.047 | 0.452 ± 0.119 | 0.662 ± 0.033 | 0.416 ± 0.070 | 0.432 ± 0.092 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 31.0 | 57.0 | 38.2 | 123.8 |
| small ResNet + CBAM, mean pool | 39.8 | 48.2 | 54.8 | 107.2 |
