# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.654 ± 0.019 | 0.589 ± 0.046 | 0.767 ± 0.041 | 0.818 ± 0.017 | 0.684 ± 0.028 |
| small ResNet + CBAM, mean pool | 0.678 ± 0.018 | 0.653 ± 0.059 | 0.722 ± 0.057 | 0.807 ± 0.018 | 0.720 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 375.4 | 261.6 | 84.0 | 277.0 |
| small ResNet + CBAM, mean pool | 416.0 | 221.0 | 100.4 | 260.6 |
