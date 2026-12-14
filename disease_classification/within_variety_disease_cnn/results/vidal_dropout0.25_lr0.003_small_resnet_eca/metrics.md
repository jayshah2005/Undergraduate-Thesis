# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.344 [0.304, 0.384] | 0.462 [0.308, 0.615] | 0.330 [0.286, 0.375] | 0.074 [0.051, 0.096] | 0.128 [0.088, 0.166] |
| small ResNet + ECA, mean pool | 0.496 [0.444, 0.544] | 0.423 [0.308, 0.538] | 0.504 [0.451, 0.558] | 0.090 [0.064, 0.118] | 0.149 [0.105, 0.193] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12 | 14 | 150 | 74 |
| small ResNet + ECA, mean pool | 11 | 15 | 111 | 113 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.516 [0.464, 0.564] | 0.503 [0.445, 0.561] | 0.545 [0.455, 0.636] | 0.713 [0.664, 0.762] | 0.590 [0.538, 0.638] |
| small ResNet + ECA, mean pool | 0.500 [0.452, 0.548] | 0.480 [0.422, 0.538] | 0.545 [0.467, 0.623] | 0.703 [0.655, 0.748] | 0.570 [0.517, 0.621] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 87 | 86 | 35 | 42 |
| small ResNet + ECA, mean pool | 83 | 90 | 35 | 42 |
