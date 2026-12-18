# Disease CNN: small ResNet + CBAM, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.535 ± 0.023 | 0.415 ± 0.079 | 0.650 ± 0.090 | 0.533 ± 0.033 | 0.463 ± 0.047 |
| small ResNet + CBAM, mean pool | 0.539 ± 0.026 | 0.452 ± 0.108 | 0.622 ± 0.091 | 0.533 ± 0.035 | 0.485 ± 0.063 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 50.6 | 71.4 | 44.8 | 83.2 |
| small ResNet + CBAM, mean pool | 55.2 | 66.8 | 48.4 | 79.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.631 ± 0.006 | 0.486 ± 0.083 | 0.710 ± 0.053 | 0.477 ± 0.006 | 0.479 ± 0.037 |
| small ResNet + CBAM, mean pool | 0.629 ± 0.031 | 0.416 ± 0.049 | 0.744 ± 0.047 | 0.471 ± 0.049 | 0.441 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 42.8 | 45.2 | 47.0 | 115.0 |
| small ResNet + CBAM, mean pool | 36.6 | 51.4 | 41.4 | 120.6 |
