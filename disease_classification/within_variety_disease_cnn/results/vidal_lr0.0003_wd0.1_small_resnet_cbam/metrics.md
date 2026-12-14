# Disease CNN: small ResNet + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.432 [0.392, 0.472] | 0.462 [0.308, 0.615] | 0.429 [0.388, 0.473] | 0.086 [0.059, 0.114] | 0.145 [0.099, 0.193] |
| small ResNet + CBAM, mean pool | 0.460 [0.420, 0.504] | 0.423 [0.308, 0.538] | 0.464 [0.420, 0.509] | 0.084 [0.061, 0.108] | 0.140 [0.102, 0.181] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 12 | 14 | 128 | 96 |
| small ResNet + CBAM, mean pool | 11 | 15 | 120 | 104 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.500 [0.456, 0.544] | 0.462 [0.405, 0.514] | 0.584 [0.494, 0.662] | 0.714 [0.667, 0.762] | 0.561 [0.511, 0.608] |
| small ResNet + CBAM, mean pool | 0.524 [0.472, 0.572] | 0.514 [0.457, 0.572] | 0.545 [0.455, 0.636] | 0.718 [0.672, 0.765] | 0.599 [0.548, 0.647] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 80 | 93 | 32 | 45 |
| small ResNet + CBAM, mean pool | 89 | 84 | 35 | 42 |
