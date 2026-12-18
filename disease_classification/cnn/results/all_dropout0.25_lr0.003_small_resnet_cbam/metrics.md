# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.652 ± 0.012 | 0.613 ± 0.023 | 0.721 ± 0.025 | 0.795 ± 0.013 | 0.692 ± 0.015 |
| small ResNet + CBAM, mean pool | 0.660 ± 0.021 | 0.631 ± 0.047 | 0.710 ± 0.032 | 0.794 ± 0.010 | 0.702 ± 0.028 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 390.4 | 246.6 | 100.6 | 260.4 |
| small ResNet + CBAM, mean pool | 402.0 | 235.0 | 104.6 | 256.4 |
