# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.619 ± 0.021 | 0.841 ± 0.044 | 0.543 ± 0.039 | 0.389 ± 0.013 | 0.531 ± 0.012 |
| small ResNet + ECA, mean pool | 0.644 ± 0.031 | 0.836 ± 0.032 | 0.578 ± 0.051 | 0.407 ± 0.021 | 0.547 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 215.4 | 40.6 | 339.4 | 402.6 |
| small ResNet + ECA, mean pool | 214.0 | 42.0 | 313.0 | 429.0 |
