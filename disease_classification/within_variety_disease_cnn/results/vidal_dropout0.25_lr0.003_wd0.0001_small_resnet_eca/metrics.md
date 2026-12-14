# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.368 [0.332, 0.404] | 0.462 [0.385, 0.538] | 0.357 [0.317, 0.397] | 0.077 [0.063, 0.092] | 0.132 [0.109, 0.158] |
| small ResNet + ECA, mean pool | 0.552 [0.500, 0.604] | 0.308 [0.192, 0.423] | 0.580 [0.527, 0.638] | 0.078 [0.054, 0.110] | 0.125 [0.085, 0.174] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12 | 14 | 144 | 80 |
| small ResNet + ECA, mean pool | 8 | 18 | 94 | 130 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.508 [0.456, 0.560] | 0.399 [0.329, 0.462] | 0.753 [0.662, 0.844] | 0.784 [0.717, 0.851] | 0.529 [0.460, 0.590] |
| small ResNet + ECA, mean pool | 0.540 [0.492, 0.588] | 0.532 [0.480, 0.590] | 0.558 [0.468, 0.649] | 0.730 [0.683, 0.778] | 0.615 [0.567, 0.660] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 69 | 104 | 19 | 58 |
| small ResNet + ECA, mean pool | 92 | 81 | 34 | 43 |
