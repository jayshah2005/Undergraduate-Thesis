# Disease CNN: small ResNet + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.540 [0.500, 0.581] | 0.664 [0.607, 0.720] | 0.447 [0.390, 0.496] | 0.477 [0.443, 0.510] | 0.555 [0.516, 0.590] |
| small ResNet + CBAM, mean pool | 0.448 [0.427, 0.468] | 0.523 [0.495, 0.551] | 0.390 [0.369, 0.418] | 0.394 [0.378, 0.411] | 0.450 [0.430, 0.470] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 71 | 36 | 78 | 63 |
| small ResNet + CBAM, mean pool | 56 | 51 | 86 | 55 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.508 [0.468, 0.552] | 0.481 [0.429, 0.541] | 0.540 [0.478, 0.602] | 0.556 [0.512, 0.602] | 0.516 [0.469, 0.563] |
| small ResNet + CBAM, mean pool | 0.464 [0.423, 0.504] | 0.333 [0.281, 0.393] | 0.619 [0.566, 0.681] | 0.511 [0.456, 0.570] | 0.404 [0.350, 0.459] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 65 | 70 | 52 | 61 |
| small ResNet + CBAM, mean pool | 45 | 90 | 43 | 70 |
