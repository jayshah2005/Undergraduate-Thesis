# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.657 ± 0.007 | 0.615 ± 0.028 | 0.731 ± 0.045 | 0.803 ± 0.020 | 0.696 ± 0.012 |
| small ResNet + CBAM, mean pool | 0.666 ± 0.012 | 0.638 ± 0.010 | 0.715 ± 0.027 | 0.798 ± 0.016 | 0.709 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 391.8 | 245.2 | 97.0 | 264.0 |
| small ResNet + CBAM, mean pool | 406.2 | 230.8 | 102.8 | 258.2 |
