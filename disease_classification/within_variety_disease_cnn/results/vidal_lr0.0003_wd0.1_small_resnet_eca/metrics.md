# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.416 [0.372, 0.464] | 0.462 [0.346, 0.577] | 0.411 [0.366, 0.460] | 0.083 [0.060, 0.106] | 0.141 [0.102, 0.179] |
| small ResNet + ECA, mean pool | 0.532 [0.488, 0.572] | 0.346 [0.231, 0.500] | 0.554 [0.509, 0.598] | 0.083 [0.055, 0.115] | 0.133 [0.088, 0.185] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 12 | 14 | 132 | 92 |
| small ResNet + ECA, mean pool | 9 | 17 | 100 | 124 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.488 [0.444, 0.532] | 0.451 [0.393, 0.503] | 0.571 [0.494, 0.650] | 0.703 [0.655, 0.750] | 0.549 [0.498, 0.596] |
| small ResNet + ECA, mean pool | 0.488 [0.440, 0.532] | 0.439 [0.382, 0.491] | 0.597 [0.506, 0.688] | 0.710 [0.658, 0.761] | 0.543 [0.491, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 78 | 95 | 33 | 44 |
| small ResNet + ECA, mean pool | 76 | 97 | 31 | 46 |
