# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.665 ± 0.014 | 0.635 ± 0.039 | 0.719 ± 0.052 | 0.801 ± 0.022 | 0.707 ± 0.019 |
| small ResNet + CBAM, mean pool | 0.652 ± 0.018 | 0.599 ± 0.053 | 0.744 ± 0.045 | 0.806 ± 0.013 | 0.686 ± 0.029 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 404.2 | 232.8 | 101.4 | 259.6 |
| small ResNet + CBAM, mean pool | 381.8 | 255.2 | 92.4 | 268.6 |
