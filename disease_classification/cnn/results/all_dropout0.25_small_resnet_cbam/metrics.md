# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.670 ± 0.014 | 0.665 ± 0.020 | 0.678 ± 0.010 | 0.784 ± 0.009 | 0.720 ± 0.015 |
| small ResNet + CBAM, mean pool | 0.652 ± 0.014 | 0.608 ± 0.039 | 0.729 ± 0.058 | 0.800 ± 0.026 | 0.690 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 423.8 | 213.2 | 116.4 | 244.6 |
| small ResNet + CBAM, mean pool | 387.4 | 249.6 | 97.8 | 263.2 |
