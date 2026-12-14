# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.484 [0.436, 0.532] | 0.385 [0.269, 0.500] | 0.496 [0.446, 0.549] | 0.081 [0.056, 0.107] | 0.134 [0.093, 0.177] |
| small ResNet + ECA, mean pool | 0.548 [0.508, 0.584] | 0.346 [0.231, 0.500] | 0.571 [0.531, 0.612] | 0.086 [0.057, 0.118] | 0.137 [0.092, 0.190] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 10 | 16 | 113 | 111 |
| small ResNet + ECA, mean pool | 9 | 17 | 96 | 128 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.496 [0.452, 0.540] | 0.445 [0.393, 0.497] | 0.610 [0.532, 0.688] | 0.720 [0.670, 0.769] | 0.550 [0.498, 0.599] |
| small ResNet + ECA, mean pool | 0.496 [0.452, 0.544] | 0.439 [0.382, 0.491] | 0.623 [0.532, 0.702] | 0.724 [0.673, 0.775] | 0.547 [0.495, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 77 | 96 | 30 | 47 |
| small ResNet + ECA, mean pool | 76 | 97 | 29 | 48 |
