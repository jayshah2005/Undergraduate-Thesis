# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.374 ± 0.060 | 0.546 ± 0.083 | 0.354 ± 0.076 | 0.089 ± 0.006 | 0.153 ± 0.011 |
| small ResNet + CBAM, mean pool | 0.370 ± 0.105 | 0.515 ± 0.140 | 0.353 ± 0.131 | 0.084 ± 0.009 | 0.144 ± 0.018 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 14.2 | 11.8 | 144.8 | 79.2 |
| small ResNet + CBAM, mean pool | 13.4 | 12.6 | 145.0 | 79.0 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.476 ± 0.025 | 0.427 ± 0.052 | 0.587 ± 0.084 | 0.700 ± 0.031 | 0.528 ± 0.039 |
| small ResNet + CBAM, mean pool | 0.525 ± 0.045 | 0.512 ± 0.063 | 0.553 ± 0.074 | 0.720 ± 0.037 | 0.597 ± 0.052 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 73.8 | 99.2 | 31.8 | 45.2 |
| small ResNet + CBAM, mean pool | 88.6 | 84.4 | 34.4 | 42.6 |
