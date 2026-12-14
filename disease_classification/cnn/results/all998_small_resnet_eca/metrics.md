# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.666 [0.652, 0.680] | 0.840 [0.809, 0.867] | 0.606 [0.590, 0.623] | 0.424 [0.411, 0.438] | 0.564 [0.545, 0.581] |
| small ResNet + ECA, mean pool | 0.659 [0.643, 0.674] | 0.812 [0.781, 0.844] | 0.606 [0.589, 0.624] | 0.416 [0.402, 0.431] | 0.550 [0.532, 0.568] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 215 | 41 | 292 | 450 |
| small ResNet + ECA, mean pool | 208 | 48 | 292 | 450 |
