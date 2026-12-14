# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.376 [0.340, 0.416] | 0.615 [0.500, 0.731] | 0.348 [0.308, 0.388] | 0.099 [0.081, 0.117] | 0.170 [0.140, 0.202] |
| small ResNet + ECA, mean pool | 0.460 [0.420, 0.504] | 0.500 [0.346, 0.654] | 0.455 [0.411, 0.500] | 0.096 [0.069, 0.125] | 0.161 [0.115, 0.209] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 16 | 10 | 146 | 78 |
| small ResNet + ECA, mean pool | 13 | 13 | 122 | 102 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.496 [0.456, 0.536] | 0.445 [0.393, 0.497] | 0.610 [0.532, 0.688] | 0.720 [0.673, 0.766] | 0.550 [0.500, 0.599] |
| small ResNet + ECA, mean pool | 0.532 [0.484, 0.580] | 0.520 [0.462, 0.578] | 0.558 [0.468, 0.649] | 0.726 [0.680, 0.773] | 0.606 [0.556, 0.650] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 77 | 96 | 30 | 47 |
| small ResNet + ECA, mean pool | 90 | 83 | 34 | 43 |
