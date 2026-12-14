# Disease CNN: small ResNet + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.448 [0.400, 0.500] | 0.423 [0.269, 0.577] | 0.451 [0.397, 0.509] | 0.082 [0.054, 0.109] | 0.138 [0.090, 0.182] |
| small ResNet + ECA, mean pool | 0.540 [0.496, 0.580] | 0.346 [0.231, 0.500] | 0.562 [0.518, 0.607] | 0.084 [0.056, 0.115] | 0.135 [0.090, 0.187] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 11 | 15 | 123 | 101 |
| small ResNet + ECA, mean pool | 9 | 17 | 98 | 126 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.492 [0.448, 0.536] | 0.462 [0.410, 0.514] | 0.558 [0.481, 0.636] | 0.702 [0.656, 0.748] | 0.557 [0.509, 0.605] |
| small ResNet + ECA, mean pool | 0.516 [0.472, 0.560] | 0.491 [0.439, 0.543] | 0.571 [0.481, 0.662] | 0.720 [0.675, 0.766] | 0.584 [0.536, 0.628] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 80 | 93 | 34 | 43 |
| small ResNet + ECA, mean pool | 85 | 88 | 33 | 44 |
