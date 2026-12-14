# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.624 [0.576, 0.668] | 0.308 [0.154, 0.462] | 0.661 [0.607, 0.710] | 0.095 [0.051, 0.140] | 0.145 [0.077, 0.214] |
| small ResNet + ECA, mean pool | 0.364 [0.324, 0.404] | 0.615 [0.538, 0.692] | 0.335 [0.290, 0.379] | 0.097 [0.083, 0.110] | 0.168 [0.144, 0.189] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 8 | 18 | 76 | 148 |
| small ResNet + ECA, mean pool | 16 | 10 | 149 | 75 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.484 [0.440, 0.528] | 0.451 [0.393, 0.509] | 0.558 [0.481, 0.636] | 0.696 [0.649, 0.741] | 0.547 [0.496, 0.596] |
| small ResNet + ECA, mean pool | 0.524 [0.472, 0.572] | 0.491 [0.428, 0.549] | 0.597 [0.506, 0.688] | 0.733 [0.680, 0.784] | 0.588 [0.532, 0.640] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 78 | 95 | 34 | 43 |
| small ResNet + ECA, mean pool | 85 | 88 | 31 | 46 |
