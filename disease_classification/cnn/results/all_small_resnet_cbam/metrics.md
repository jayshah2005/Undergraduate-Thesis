# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.669 ± 0.019 | 0.662 ± 0.059 | 0.681 ± 0.057 | 0.787 ± 0.017 | 0.718 ± 0.030 |
| small ResNet + CBAM, mean pool | 0.649 ± 0.012 | 0.588 ± 0.023 | 0.757 ± 0.033 | 0.811 ± 0.017 | 0.681 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 422.0 | 215.0 | 115.2 | 245.8 |
| small ResNet + CBAM, mean pool | 374.4 | 262.6 | 87.6 | 273.4 |
