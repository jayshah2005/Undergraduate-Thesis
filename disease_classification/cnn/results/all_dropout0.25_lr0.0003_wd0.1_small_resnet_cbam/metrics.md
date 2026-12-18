# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.650 ± 0.017 | 0.593 ± 0.036 | 0.752 ± 0.037 | 0.809 ± 0.017 | 0.683 ± 0.023 |
| small ResNet + CBAM, mean pool | 0.663 ± 0.016 | 0.631 ± 0.060 | 0.718 ± 0.066 | 0.800 ± 0.020 | 0.704 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 377.6 | 259.4 | 89.6 | 271.4 |
| small ResNet + CBAM, mean pool | 402.0 | 235.0 | 101.8 | 259.2 |
