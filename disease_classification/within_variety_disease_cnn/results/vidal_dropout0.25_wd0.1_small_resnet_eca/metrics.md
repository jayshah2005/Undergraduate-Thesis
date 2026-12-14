# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.424 [0.380, 0.472] | 0.500 [0.385, 0.615] | 0.415 [0.366, 0.464] | 0.090 [0.068, 0.113] | 0.153 [0.115, 0.191] |
| small ResNet + ECA, mean pool | 0.344 [0.308, 0.380] | 0.615 [0.538, 0.692] | 0.312 [0.272, 0.353] | 0.094 [0.081, 0.107] | 0.163 [0.140, 0.185] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 13 | 13 | 131 | 93 |
| small ResNet + ECA, mean pool | 16 | 10 | 154 | 70 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.476 [0.436, 0.516] | 0.445 [0.399, 0.491] | 0.545 [0.481, 0.610] | 0.688 [0.649, 0.728] | 0.540 [0.496, 0.583] |
| small ResNet + ECA, mean pool | 0.504 [0.464, 0.544] | 0.538 [0.491, 0.584] | 0.429 [0.351, 0.506] | 0.679 [0.644, 0.714] | 0.600 [0.562, 0.636] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 77 | 96 | 35 | 42 |
| small ResNet + ECA, mean pool | 93 | 80 | 44 | 33 |
