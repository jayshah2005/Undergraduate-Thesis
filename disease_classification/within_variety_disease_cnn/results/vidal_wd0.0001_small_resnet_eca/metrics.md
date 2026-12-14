# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.532 [0.488, 0.576] | 0.385 [0.269, 0.500] | 0.549 [0.500, 0.598] | 0.090 [0.060, 0.118] | 0.146 [0.097, 0.191] |
| small ResNet + ECA, mean pool | 0.384 [0.344, 0.424] | 0.538 [0.462, 0.615] | 0.366 [0.326, 0.406] | 0.090 [0.076, 0.105] | 0.154 [0.131, 0.181] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 10 | 16 | 101 | 123 |
| small ResNet + ECA, mean pool | 14 | 12 | 142 | 82 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.496 [0.452, 0.540] | 0.462 [0.405, 0.515] | 0.571 [0.494, 0.636] | 0.708 [0.664, 0.748] | 0.559 [0.509, 0.608] |
| small ResNet + ECA, mean pool | 0.524 [0.468, 0.572] | 0.497 [0.434, 0.561] | 0.584 [0.494, 0.675] | 0.729 [0.679, 0.775] | 0.591 [0.533, 0.643] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 80 | 93 | 33 | 44 |
| small ResNet + ECA, mean pool | 86 | 87 | 32 | 45 |
