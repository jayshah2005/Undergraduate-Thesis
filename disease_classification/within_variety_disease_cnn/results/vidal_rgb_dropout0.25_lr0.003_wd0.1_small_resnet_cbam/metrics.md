# Disease CNN: small ResNet + CBAM, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.541 ± 0.147 | 0.354 ± 0.195 | 0.562 ± 0.185 | 0.082 ± 0.018 | 0.131 ± 0.037 |
| small ResNet + CBAM, mean pool | 0.489 ± 0.200 | 0.438 ± 0.246 | 0.495 ± 0.251 | 0.088 ± 0.018 | 0.142 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 9.2 | 16.8 | 98.0 | 126.0 |
| small ResNet + CBAM, mean pool | 11.4 | 14.6 | 113.2 | 110.8 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.478 ± 0.015 | 0.423 ± 0.041 | 0.603 ± 0.049 | 0.706 ± 0.010 | 0.528 ± 0.030 |
| small ResNet + CBAM, mean pool | 0.482 ± 0.023 | 0.414 ± 0.039 | 0.634 ± 0.053 | 0.718 ± 0.024 | 0.524 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 73.2 | 99.8 | 30.6 | 46.4 |
| small ResNet + CBAM, mean pool | 71.6 | 101.4 | 28.2 | 48.8 |
