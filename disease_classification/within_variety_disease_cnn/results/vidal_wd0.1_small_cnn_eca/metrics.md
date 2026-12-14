# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.548 [0.512, 0.588] | 0.308 [0.192, 0.423] | 0.576 [0.536, 0.616] | 0.078 [0.054, 0.103] | 0.124 [0.086, 0.164] |
| CNN + ECA, mean pool | 0.492 [0.444, 0.536] | 0.346 [0.231, 0.462] | 0.509 [0.460, 0.558] | 0.076 [0.051, 0.104] | 0.124 [0.084, 0.170] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 8 | 18 | 95 | 129 |
| CNN + ECA, mean pool | 9 | 17 | 110 | 114 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.500 [0.456, 0.544] | 0.486 [0.434, 0.538] | 0.532 [0.455, 0.610] | 0.700 [0.659, 0.740] | 0.573 [0.526, 0.617] |
| CNN + ECA, mean pool | 0.496 [0.448, 0.540] | 0.451 [0.393, 0.503] | 0.597 [0.519, 0.675] | 0.716 [0.670, 0.759] | 0.553 [0.498, 0.599] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 84 | 89 | 36 | 41 |
| CNN + ECA, mean pool | 78 | 95 | 31 | 46 |
