# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.344 [0.308, 0.380] | 0.615 [0.500, 0.731] | 0.312 [0.277, 0.353] | 0.094 [0.077, 0.112] | 0.163 [0.134, 0.194] |
| small ResNet + ECA, mean pool | 0.456 [0.416, 0.500] | 0.500 [0.346, 0.654] | 0.451 [0.406, 0.496] | 0.096 [0.069, 0.124] | 0.160 [0.115, 0.208] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 16 | 10 | 154 | 70 |
| small ResNet + ECA, mean pool | 13 | 13 | 123 | 101 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.496 [0.452, 0.540] | 0.462 [0.410, 0.515] | 0.571 [0.481, 0.650] | 0.708 [0.660, 0.757] | 0.559 [0.509, 0.606] |
| small ResNet + ECA, mean pool | 0.516 [0.468, 0.564] | 0.497 [0.445, 0.549] | 0.558 [0.468, 0.649] | 0.717 [0.669, 0.765] | 0.587 [0.538, 0.633] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 80 | 93 | 33 | 44 |
| small ResNet + ECA, mean pool | 86 | 87 | 34 | 43 |
