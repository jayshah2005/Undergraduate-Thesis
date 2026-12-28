# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.663 ± 0.024 | 0.640 ± 0.071 | 0.704 ± 0.073 | 0.795 ± 0.029 | 0.706 ± 0.038 |
| small ResNet + ECA, mean pool | 0.660 ± 0.018 | 0.619 ± 0.063 | 0.731 ± 0.064 | 0.805 ± 0.023 | 0.698 ± 0.033 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 407.4 | 229.6 | 107.0 | 254.0 |
| small ResNet + ECA, mean pool | 394.4 | 242.6 | 97.0 | 264.0 |
