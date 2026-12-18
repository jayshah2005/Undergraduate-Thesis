# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.342 ± 0.038 | 0.569 ± 0.069 | 0.316 ± 0.049 | 0.088 ± 0.006 | 0.152 ± 0.012 |
| small ResNet + CBAM, mean pool | 0.385 ± 0.094 | 0.531 ± 0.103 | 0.368 ± 0.114 | 0.089 ± 0.012 | 0.152 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 14.8 | 11.2 | 153.2 | 70.8 |
| small ResNet + CBAM, mean pool | 13.8 | 12.2 | 141.6 | 82.4 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.479 ± 0.023 | 0.450 ± 0.047 | 0.545 ± 0.111 | 0.693 ± 0.042 | 0.543 ± 0.031 |
| small ResNet + CBAM, mean pool | 0.478 ± 0.017 | 0.435 ± 0.053 | 0.577 ± 0.072 | 0.699 ± 0.016 | 0.534 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 77.8 | 95.2 | 35.0 | 42.0 |
| small ResNet + CBAM, mean pool | 75.2 | 97.8 | 32.6 | 44.4 |
