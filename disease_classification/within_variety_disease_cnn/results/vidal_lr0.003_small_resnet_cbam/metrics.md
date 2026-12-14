# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.324 [0.288, 0.364] | 0.500 [0.385, 0.615] | 0.304 [0.263, 0.344] | 0.077 [0.061, 0.093] | 0.133 [0.106, 0.161] |
| small ResNet + CBAM, mean pool | 0.368 [0.332, 0.408] | 0.500 [0.462, 0.577] | 0.353 [0.312, 0.393] | 0.082 [0.073, 0.096] | 0.141 [0.126, 0.164] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 13 | 13 | 156 | 68 |
| small ResNet + CBAM, mean pool | 13 | 13 | 145 | 79 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.504 [0.460, 0.548] | 0.486 [0.428, 0.543] | 0.545 [0.468, 0.623] | 0.706 [0.661, 0.748] | 0.575 [0.525, 0.622] |
| small ResNet + CBAM, mean pool | 0.496 [0.448, 0.540] | 0.474 [0.416, 0.532] | 0.545 [0.480, 0.610] | 0.701 [0.655, 0.740] | 0.566 [0.514, 0.613] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 84 | 89 | 35 | 42 |
| small ResNet + CBAM, mean pool | 82 | 91 | 35 | 42 |
