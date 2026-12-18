# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.491 ± 0.091 | 0.446 ± 0.080 | 0.496 ± 0.110 | 0.094 ± 0.012 | 0.155 ± 0.015 |
| small ResNet + CBAM, mean pool | 0.573 ± 0.103 | 0.369 ± 0.155 | 0.596 ± 0.131 | 0.093 ± 0.023 | 0.146 ± 0.042 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 11.6 | 14.4 | 112.8 | 111.2 |
| small ResNet + CBAM, mean pool | 9.6 | 16.4 | 90.4 | 133.6 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.474 ± 0.010 | 0.399 ± 0.028 | 0.644 ± 0.040 | 0.716 ± 0.012 | 0.512 ± 0.021 |
| small ResNet + CBAM, mean pool | 0.473 ± 0.016 | 0.412 ± 0.048 | 0.610 ± 0.071 | 0.705 ± 0.020 | 0.518 ± 0.035 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 69.0 | 104.0 | 27.4 | 49.6 |
| small ResNet + CBAM, mean pool | 71.2 | 101.8 | 30.0 | 47.0 |
