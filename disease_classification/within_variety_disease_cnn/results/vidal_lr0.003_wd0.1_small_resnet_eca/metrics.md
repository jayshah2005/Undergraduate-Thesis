# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.504 [0.452, 0.560] | 0.423 [0.308, 0.577] | 0.513 [0.455, 0.571] | 0.092 [0.064, 0.122] | 0.151 [0.106, 0.200] |
| small ResNet + ECA, mean pool | 0.464 [0.436, 0.492] | 0.346 [0.231, 0.423] | 0.478 [0.446, 0.509] | 0.071 [0.051, 0.089] | 0.118 [0.083, 0.148] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11 | 15 | 109 | 115 |
| small ResNet + ECA, mean pool | 9 | 17 | 117 | 107 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.472 [0.428, 0.516] | 0.422 [0.370, 0.474] | 0.584 [0.506, 0.662] | 0.695 [0.645, 0.744] | 0.525 [0.473, 0.574] |
| small ResNet + ECA, mean pool | 0.532 [0.480, 0.580] | 0.520 [0.457, 0.584] | 0.558 [0.468, 0.649] | 0.726 [0.678, 0.771] | 0.606 [0.550, 0.656] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 73 | 100 | 32 | 45 |
| small ResNet + ECA, mean pool | 90 | 83 | 34 | 43 |
